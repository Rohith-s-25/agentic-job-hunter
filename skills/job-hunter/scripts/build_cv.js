// Build an ATS-safe one-page A4 CV from a JSON spec.
// Usage: node build_cv.js spec.json out.docx
// Layout: left-aligned header with optional headline, italic employer, optional location,
//   muted grey dates, accent-coloured section headings and rule, and clickable
//   linkedin.com / github.com links anywhere in the text. Old specs still build.
const fs = require('fs');
const {
  Document, Packer, Paragraph, TextRun, AlignmentType, LevelFormat,
  TabStopType, BorderStyle, ExternalHyperlink,
} = require('docx');

const spec = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const out = process.argv[3];
const L = spec.layout || {};
const font = L.font || 'Arial';
const body = Math.round((L.bodyPt || 10) * 2);       // half-points
const small = Math.round((L.contactPt || 9.5) * 2);
const nameSz = Math.round((L.namePt || 18) * 2);
const headSz = Math.round((L.headPt || 11) * 2);
const line = L.line || 252;                          // 240 = single
const bulletAfter = L.bulletAfter ?? 20;
const sectionBefore = L.sectionBefore ?? 140;
const sectionAfter = L.sectionAfter ?? 60;
const roleBefore = L.roleBefore ?? 80;
const margin = L.margin || 680;
const accent = L.accent || '1F3864';                 // headings + rule (text colour does not affect ATS)
const muted = L.muted || '555555';                   // dates and locations
const hAlign = (L.headerAlign || 'left') === 'center' ? AlignmentType.CENTER : AlignmentType.LEFT;
const pageW = 11906, pageH = 16838;
const textW = pageW - 2 * margin;

const run = (text, o = {}) => new TextRun({
  text, font, size: o.size || body, bold: o.bold, italics: o.italics, color: o.color,
});

// Turn linkedin.com/... and github.com/... text into clickable links (the visible text stays the same).
const LINK = /((?:https?:\/\/)?(?:www\.)?(?:linkedin\.com|github\.com)\/[^\s·,;)]+)/;
const linked = (text, o) => text.split(LINK).filter(Boolean).map(part => LINK.test(part)
  ? new ExternalHyperlink({ link: part.startsWith('http') ? part : `https://${part}`,
      children: [run(part, { ...o, color: o.color || accent })] })
  : run(part, o));

// Parse **bold** segments inside a string.
const rich = (s, o = {}) => s.split(/(\*\*[^*]+\*\*)/).filter(Boolean).flatMap(seg =>
  seg.startsWith('**') ? linked(seg.slice(2, -2), { ...o, bold: true }) : linked(seg, o));

const para = (children, o = {}) => new Paragraph({
  children, alignment: o.align, spacing: { before: o.before || 0, after: o.after || 0, line },
  tabStops: o.tab ? [{ type: TabStopType.RIGHT, position: textW }] : undefined,
  border: o.border ? { bottom: { style: BorderStyle.SINGLE, size: 6, color: accent, space: 1 } } : undefined,
  keepNext: o.keepNext,
});

const bullet = (s) => new Paragraph({
  children: rich(s), numbering: { reference: 'bullets', level: 0 },
  spacing: { before: 0, after: bulletAfter, line },
});

const heading = (t) => para([run(t.toUpperCase(), { bold: true, size: headSz, color: accent })],
  { before: sectionBefore, after: sectionAfter, border: true, keepNext: true });

const kids = [];
kids.push(para([run(spec.name, { bold: true, size: nameSz })], { align: hAlign, after: spec.headline ? 0 : 40 }));
if (spec.headline) kids.push(para([run(spec.headline, { size: body + 2, color: accent })], { align: hAlign, after: 40 }));
for (const c of spec.contact) kids.push(para(rich(c, { size: small }), { align: hAlign, after: 0 }));

for (const sec of spec.sections) {
  kids.push(heading(sec.title));
  if (sec.text) kids.push(para(rich(sec.text), { after: 0 }));
  for (const line_ of sec.lines || []) kids.push(para(rich(line_), { after: bulletAfter }));
  for (const it of sec.items || []) {
    // One line per entry: **Title** | *Employer*, Location <right tab> dates
    const left = [run(it.title, { bold: true })];
    if (it.org) left.push(run(' | ', { color: muted }), ...linked(it.org, { italics: true }));
    if (it.loc) left.push(run(`, ${it.loc}`, { color: muted }));
    if (it.date) left.push(run(`\t${it.date}`, { color: muted }));
    kids.push(para(left, { tab: !!it.date, before: roleBefore, after: it.sub ? 0 : 20, keepNext: true }));
    if (it.sub) kids.push(para([run(it.sub, { italics: true })], { after: 20, keepNext: true }));
    for (const b of it.bullets || []) kids.push(bullet(b));
  }
  for (const b of sec.bullets || []) kids.push(bullet(b));
}

const doc = new Document({
  creator: spec.name, title: `${spec.name} CV`, description: '',
  styles: { default: { document: { run: { font, size: body } } } },
  numbering: { config: [{ reference: 'bullets', levels: [{
    level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT,
    style: { paragraph: { indent: { left: 300, hanging: 220 } } },
  }] }] },
  sections: [{ properties: { page: { size: { width: pageW, height: pageH },
    margin: { top: margin, bottom: margin, left: margin, right: margin } } }, children: kids }],
});

Packer.toBuffer(doc).then(b => { fs.writeFileSync(out, b); console.log('wrote', out); });
