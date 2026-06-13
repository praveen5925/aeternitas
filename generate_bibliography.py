from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

doc = Document()

style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)

for section in doc.sections:
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.18)
    section.right_margin = Cm(2.54)

def add_heading_custom(text, level=1, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER):
    h = doc.add_heading(text, level=level)
    h.alignment = align
    for run in h.runs:
        run.font.color.rgb = RGBColor(0, 0, 0)
        run.font.name = 'Times New Roman'
    return h

def add_para(text, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=4):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.5
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(size)
    run.bold = bold
    return p

def add_ref(num, text, link):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.5
    r = p.add_run(f'[{num}] ')
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(11)
    r = p.add_run(f'{text}')
    r.font.name = 'Times New Roman'
    r.font.size = Pt(11)
    r = p.add_run(f'\n    {link}')
    r.font.name = 'Times New Roman'
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(0, 0, 180)
    return p

# ==================== BIBLIOGRAPHY ====================
for _ in range(4):
    doc.add_paragraph()

add_heading_custom('BIBLIOGRAPHY', level=1)
doc.add_paragraph()

add_ref(1, 'React Official Documentation - Building user interfaces with React',
        'https://react.dev/')

add_ref(2, 'Vite Official Documentation - Next Generation Frontend Tooling',
        'https://vitejs.dev/')

add_ref(3, 'Node.js Official Documentation - JavaScript Runtime Environment',
        'https://nodejs.org/en/docs/')

add_ref(4, 'Express.js Official Documentation - Web Framework for Node.js',
        'https://expressjs.com/')

add_ref(5, 'MongoDB Official Documentation - NoSQL Database',
        'https://www.mongodb.com/docs/')

add_ref(6, 'Mongoose Official Documentation - MongoDB ODM for Node.js',
        'https://mongoosejs.com/docs/')

add_ref(7, 'Tailwind CSS Official Documentation - Utility-First CSS Framework',
        'https://tailwindcss.com/docs/')

add_ref(8, 'Redux Toolkit Official Documentation - State Management for React',
        'https://redux-toolkit.js.org/')

add_ref(9, 'Framer Motion Documentation - Animation Library for React',
        'https://www.framer.com/motion/')

add_ref(10, 'Razorpay Payment Gateway API Documentation',
        'https://razorpay.com/docs/')

add_ref(11, 'Cloudinary Image and Video Management API Documentation',
        'https://cloudinary.com/documentation')

add_ref(12, 'JWT (JSON Web Tokens) Introduction - RFC 7519 Standard',
        'https://jwt.io/introduction')

add_ref(13, 'bcrypt.js - Password Hashing Library for Node.js',
        'https://github.com/kelektiv/node.bcrypt.js')

add_ref(14, 'Axios HTTP Client Documentation - Promise-based HTTP Client',
        'https://axios-http.com/docs/intro')

add_ref(15, 'React Icons Library - Popular Icon Packs for React',
        'https://react-icons.github.io/react-icons/')

add_ref(16, 'Mozilla Developer Network (MDN) - Web Development Resources',
        'https://developer.mozilla.org/')

add_ref(17, 'Postman API Platform - Testing and Documenting APIs',
        'https://www.postman.com/')

add_ref(18, 'GitHub Documentation - Version Control and Collaboration',
        'https://docs.github.com/')

add_ref(19, 'NPM (Node Package Manager) Documentation',
        'https://docs.npmjs.com/')

add_ref(20, 'Python Docx Library - Generating Microsoft Word Documents with Python',
        'https://python-docx.readthedocs.io/')

# ==================== SAVE ====================
output_path = r'C:\.vscode\1\12_Bibliography.docx'
doc.save(output_path)
print(f'Document saved to: {output_path}')
print(f'Approximate pages: 1')
