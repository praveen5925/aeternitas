svg = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 800" width="1100" height="800">
  <defs>
    <style>
      .title { font: bold 20px Times New Roman; fill: #1a1a2e; }
      .subtitle { font: 13px Times New Roman; fill: #666; }
      .entity-name { font: bold 14px Times New Roman; fill: #fff; }
      .attr-name { font: 10px Consolas; fill: #1a1a2e; }
      .attr-pk { font: 10px Consolas; fill: #800020; font-weight: bold; }
      .attr-fk { font: 10px Consolas; fill: #d4af37; font-weight: bold; }
      .rel-label { font: 10px Times New Roman; fill: #555; font-weight: bold; }
    </style>
  </defs>

  <text x="550" y="30" text-anchor="middle" class="title">Entity Relationship Diagram (ER Diagram)</text>
  <text x="550" y="50" text-anchor="middle" class="subtitle">AETERNITAS - Database Schema Design</text>

  <!-- ============ ENTITY: User ============ -->
  <g transform="translate(40,80)">
    <rect x="0" y="0" width="180" height="30" rx="5" ry="5" fill="#800020"/>
    <text x="90" y="20" text-anchor="middle" class="entity-name">User</text>
    <rect x="0" y="30" width="180" height="170" fill="#fdf6ec" stroke="#800020" stroke-width="1.5"/>
    <text x="8" y="48" class="attr-pk">PK  _id: ObjectId</text>
    <text x="8" y="64" class="attr-name">name: String</text>
    <text x="8" y="80" class="attr-name">email: String [unique]</text>
    <text x="8" y="96" class="attr-name">password: String</text>
    <text x="8" y="112" class="attr-name">avatar: String</text>
    <text x="8" y="128" class="attr-name">isAdmin: Boolean</text>
    <text x="8" y="144" class="attr-name">phone: String</text>
    <text x="8" y="160" class="attr-name">address: Object</text>
    <text x="8" y="176" class="attr-name">isVerified: Boolean</text>
    <text x="8" y="192" class="attr-name">createdAt: Date</text>
  </g>

  <!-- ============ ENTITY: Product ============ -->
  <g transform="translate(460,70)">
    <rect x="0" y="0" width="200" height="30" rx="5" ry="5" fill="#800020"/>
    <text x="100" y="20" text-anchor="middle" class="entity-name">Product</text>
    <rect x="0" y="30" width="200" height="230" fill="#fdf6ec" stroke="#800020" stroke-width="1.5"/>
    <text x="8" y="48" class="attr-pk">PK  _id: ObjectId</text>
    <text x="8" y="64" class="attr-name">name: String</text>
    <text x="8" y="80" class="attr-name">slug: String [unique]</text>
    <text x="8" y="96" class="attr-fk">FK  category: ObjectId</text>
    <text x="8" y="112" class="attr-name">images: String[]</text>
    <text x="8" y="128" class="attr-name">description: String</text>
    <text x="8" y="144" class="attr-name">price: Number</text>
    <text x="8" y="160" class="attr-name">originalPrice: Number</text>
    <text x="8" y="176" class="attr-name">metal: String</text>
    <text x="8" y="192" class="attr-name">purity: String</text>
    <text x="8" y="208" class="attr-name">weight: String</text>
    <text x="8" y="224" class="attr-name">rating: Number</text>
    <text x="8" y="240" class="attr-name">stock: Number</text>
    <text x="8" y="256" class="attr-name">isFeatured: Boolean</text>
  </g>

  <!-- ============ ENTITY: Category ============ -->
  <g transform="translate(460,380)">
    <rect x="0" y="0" width="200" height="30" rx="5" ry="5" fill="#800020"/>
    <text x="100" y="20" text-anchor="middle" class="entity-name">Category</text>
    <rect x="0" y="30" width="200" height="80" fill="#fdf6ec" stroke="#800020" stroke-width="1.5"/>
    <text x="8" y="48" class="attr-pk">PK  _id: ObjectId</text>
    <text x="8" y="64" class="attr-name">name: String</text>
    <text x="8" y="80" class="attr-name">slug: String [unique]</text>
    <text x="8" y="96" class="attr-name">image: String</text>
  </g>

  <!-- ============ ENTITY: Order ============ -->
  <g transform="translate(40,340)">
    <rect x="0" y="0" width="180" height="30" rx="5" ry="5" fill="#800020"/>
    <text x="90" y="20" text-anchor="middle" class="entity-name">Order</text>
    <rect x="0" y="30" width="180" height="200" fill="#fdf6ec" stroke="#800020" stroke-width="1.5"/>
    <text x="8" y="48" class="attr-pk">PK  _id: ObjectId</text>
    <text x="8" y="64" class="attr-fk">FK  user: ObjectId</text>
    <text x="8" y="80" class="attr-name">orderItems: Array</text>
    <text x="8" y="96" class="attr-name">shippingAddress: Object</text>
    <text x="8" y="112" class="attr-name">paymentMethod: String</text>
    <text x="8" y="128" class="attr-name">itemsPrice: Number</text>
    <text x="8" y="144" class="attr-name">taxPrice: Number</text>
    <text x="8" y="160" class="attr-name">totalPrice: Number</text>
    <text x="8" y="176" class="attr-name">isPaid: Boolean</text>
    <text x="8" y="192" class="attr-name">status: String</text>
    <text x="8" y="208" class="attr-name">createdAt: Date</text>
  </g>

  <!-- ============ ENTITY: Review ============ -->
  <g transform="translate(40,610)">
    <rect x="0" y="0" width="180" height="30" rx="5" ry="5" fill="#800020"/>
    <text x="90" y="20" text-anchor="middle" class="entity-name">Review</text>
    <rect x="0" y="30" width="180" height="110" fill="#fdf6ec" stroke="#800020" stroke-width="1.5"/>
    <text x="8" y="48" class="attr-pk">PK  _id: ObjectId</text>
    <text x="8" y="64" class="attr-fk">FK  user: ObjectId</text>
    <text x="8" y="80" class="attr-fk">FK  product: ObjectId</text>
    <text x="8" y="96" class="attr-name">rating: Number</text>
    <text x="8" y="112" class="attr-name">comment: String</text>
    <text x="8" y="128" class="attr-name">createdAt: Date</text>
  </g>

  <!-- ============ ENTITY: Cart ============ -->
  <g transform="translate(280,610)">
    <rect x="0" y="0" width="180" height="30" rx="5" ry="5" fill="#800020"/>
    <text x="90" y="20" text-anchor="middle" class="entity-name">Cart</text>
    <rect x="0" y="30" width="180" height="80" fill="#fdf6ec" stroke="#800020" stroke-width="1.5"/>
    <text x="8" y="48" class="attr-pk">PK  _id: ObjectId</text>
    <text x="8" y="64" class="attr-fk">FK  user: ObjectId</text>
    <text x="8" y="80" class="attr-name">items: CartItem[]</text>
    <text x="8" y="96" class="attr-name">createdAt: Date</text>
  </g>

  <!-- ============ ENTITY: Wishlist ============ -->
  <g transform="translate(520,610)">
    <rect x="0" y="0" width="180" height="30" rx="5" ry="5" fill="#800020"/>
    <text x="90" y="20" text-anchor="middle" class="entity-name">Wishlist</text>
    <rect x="0" y="30" width="180" height="80" fill="#fdf6ec" stroke="#800020" stroke-width="1.5"/>
    <text x="8" y="48" class="attr-pk">PK  _id: ObjectId</text>
    <text x="8" y="64" class="attr-fk">FK  user: ObjectId</text>
    <text x="8" y="80" class="attr-name">products: ObjectId[]</text>
    <text x="8" y="96" class="attr-name">createdAt: Date</text>
  </g>

  <!-- ============ ENTITY: Coupon ============ -->
  <g transform="translate(760,610)">
    <rect x="0" y="0" width="180" height="30" rx="5" ry="5" fill="#800020"/>
    <text x="90" y="20" text-anchor="middle" class="entity-name">Coupon</text>
    <rect x="0" y="30" width="180" height="95" fill="#fdf6ec" stroke="#800020" stroke-width="1.5"/>
    <text x="8" y="48" class="attr-pk">PK  _id: ObjectId</text>
    <text x="8" y="64" class="attr-name">code: String [unique]</text>
    <text x="8" y="80" class="attr-name">discount: Number</text>
    <text x="8" y="96" class="attr-name">type: String</text>
    <text x="8" y="112" class="attr-name">expiresAt: Date</text>
    <text x="8" y="128" class="attr-name">isActive: Boolean</text>
  </g>

  <!-- ============ RELATIONSHIPS ============ -->

  <!-- User 1 to * Order -->
  <line x1="220" y1="130" x2="270" y2="400" stroke="#d4af37" stroke-width="2"/>
  <text x="245" y="260" class="rel-label">1</text>
  <text x="260" y="300" class="rel-label">*</text>
  <text x="230" y="340" transform="rotate(-60,230,340)" class="rel-label">places</text>

  <!-- User 1 to 1 Cart -->
  <line x1="220" y1="200" x2="370" y2="640" stroke="#d4af37" stroke-width="2"/>
  <text x="260" y="390" class="rel-label">1</text>
  <text x="290" y="420" class="rel-label">1</text>
  <text x="270" y="480" transform="rotate(-30,270,480)" class="rel-label">has</text>

  <!-- User 1 to * Review -->
  <line x1="120" y1="250" x2="120" y2="610" stroke="#d4af37" stroke-width="2"/>
  <text x="110" y="400" class="rel-label">1</text>
  <text x="110" y="430" class="rel-label">*</text>
  <text x="100" y="500" transform="rotate(-90,100,500)" class="rel-label">writes</text>

  <!-- Category 1 to * Product -->
  <line x1="560" y1="460" x2="560" y2="300" stroke="#d4af37" stroke-width="2"/>
  <text x="570" y="400" class="rel-label">1</text>
  <text x="570" y="370" class="rel-label">*</text>

  <!-- Product 1 to * Review -->
  <line x1="460" y1="220" x2="220" y2="660" stroke="#d4af37" stroke-width="2"/>
  <text x="350" y="490" class="rel-label">1</text>
  <text x="320" y="520" class="rel-label">*</text>
  <text x="370" y="550" transform="rotate(-30,370,550)" class="rel-label">has</text>

  <!-- User 1 to * Wishlist -->
  <line x1="220" y1="180" x2="610" y2="640" stroke="#d4af37" stroke-width="2"/>
  <text x="380" y="380" class="rel-label">1</text>
  <text x="430" y="420" class="rel-label">1</text>
  <text x="400" y="480" transform="rotate(-25,400,480)" class="rel-label">owns</text>

  <!-- Legend -->
  <g transform="translate(760,80)">
    <rect x="0" y="0" width="280" height="110" fill="#fafafa" stroke="#ccc" stroke-width="1" rx="5"/>
    <text x="140" y="18" text-anchor="middle" font="bold 12px Times New Roman" fill="#1a1a2e">Legend</text>
    <rect x="15" y="30" width="16" height="16" rx="3" fill="#fdf6ec" stroke="#800020" stroke-width="1.5"/>
    <text x="38" y="43" font="10px Times New Roman" fill="#333">Entity (MongoDB Collection)</text>
    <text x="15" y="62" class="attr-pk">PK  _id: ObjectId</text>
    <text x="15" y="78" class="attr-fk">FK  ref: ObjectId</text>
    <text x="15" y="94" class="attr-name">attribute: Type</text>
  </g>
</svg>'''

import os, xml.etree.ElementTree as ET
out = r'C:\.vscode\1\diagrams'
os.makedirs(out, exist_ok=True)
path = os.path.join(out, 'er_diagram.svg')
with open(path, 'w', encoding='utf-8') as f:
    f.write(svg)
ET.parse(path)
print(f'Generated: er_diagram.svg (valid XML)')
