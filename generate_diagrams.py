import os

OUT = r'C:\.vscode\1\diagrams'

# ==================== DFD LEVEL 0 ====================
dfd0 = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="800" height="500">
  <defs>
    <style>
      .title { font: bold 20px Times New Roman; fill: #1a1a2e; }
      .subtitle { font: 14px Times New Roman; fill: #666; }
      .entity { font: bold 16px Times New Roman; fill: #1a1a2e; }
      .entity-label { font: 13px Times New Roman; fill: #555; }
      .process { font: bold 15px Times New Roman; fill: #1a1a2e; }
      .process-label { font: 12px Times New Roman; fill: #555; }
      .flow { font: 12px Times New Roman; fill: #800020; }
      .flow-bold { font: bold 12px Times New Roman; fill: #800020; }
    </style>
    <marker id="arrow" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" orient="auto">
      <path d="M0,0 L10,5 L0,10 Z" fill="#800020"/>
    </marker>
  </defs>

  <!-- Title -->
  <text x="400" y="35" text-anchor="middle" class="title">Data Flow Diagram (Level 0 - Context Diagram)</text>
  <text x="400" y="58" text-anchor="middle" class="subtitle">AETERNITAS - Luxury Jewellery E-Commerce Platform</text>

  <!-- Central Process -->
  <rect x="250" y="180" width="300" height="140" rx="10" ry="10" fill="#f5e6d3" stroke="#d4af37" stroke-width="3"/>
  <text x="400" y="225" text-anchor="middle" class="process">AETERNITAS</text>
  <text x="400" y="248" text-anchor="middle" class="process">E-Commerce System</text>
  <text x="400" y="275" text-anchor="middle" class="process-label">Product Catalog | Cart | Checkout</text>
  <text x="400" y="295" text-anchor="middle" class="process-label">Auth | Payment | Admin</text>

  <!-- External Entity: Customer -->
  <rect x="30" y="200" width="160" height="90" rx="5" ry="5" fill="#e8f4f8" stroke="#1a1a2e" stroke-width="2"/>
  <text x="110" y="240" text-anchor="middle" class="entity">Customer</text>
  <text x="110" y="260" text-anchor="middle" class="entity-label">(End User)</text>

  <!-- External Entity: Admin -->
  <rect x="610" y="200" width="160" height="90" rx="5" ry="5" fill="#e8f4f8" stroke="#1a1a2e" stroke-width="2"/>
  <text x="690" y="240" text-anchor="middle" class="entity">Administrator</text>
  <text x="690" y="260" text-anchor="middle" class="entity-label">(Platform Manager)</text>

  <!-- External Entity: Razorpay -->
  <rect x="280" y="360" width="240" height="70" rx="5" ry="5" fill="#e8f4f8" stroke="#1a1a2e" stroke-width="2"/>
  <text x="400" y="398" text-anchor="middle" class="entity">Razorpay</text>
  <text x="400" y="418" text-anchor="middle" class="entity-label">(Payment Gateway)</text>

  <!-- Flows: Customer -> System -->
  <path d="M190,230 L250,230" stroke="#800020" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="220" y="220" text-anchor="middle" class="flow">Browse Products</text>
  <path d="M190,250 L250,250" stroke="#800020" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="220" y="242" text-anchor="middle" class="flow">Place Order</text>

  <!-- Flows: System -> Customer -->
  <path d="M550,240 L610,240" stroke="#800020" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="580" y="230" text-anchor="middle" class="flow">Product Data</text>
  <text x="580" y="250" text-anchor="middle" class="flow">Order Confirmation</text>

  <!-- Flows: System -> Admin -->
  <path d="M550,260 L610,260" stroke="#800020" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="580" y="272" text-anchor="middle" class="flow">Analytics &amp; Reports</text>
  <path d="M610,280 L550,280" stroke="#800020" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="580" y="292" text-anchor="middle" class="flow">Manage Products/Orders</text>

  <!-- Flows: System -> Razorpay -->
  <path d="M400,320 L400,360" stroke="#800020" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="430" y="340" text-anchor="middle" class="flow">Payment Request</text>
  <!-- Flows: Razorpay -> System -->
  <path d="M420,360 L460,360" stroke="#800020" stroke-width="2"/>
  <path d="M460,360 L460,320 L400,320" stroke="#800020" stroke-width="1" fill="none" marker-end="url(#arrow)"/>
  <text x="470" y="340" text-anchor="middle" class="flow">Payment Response</text>

  <!-- Legend -->
  <rect x="30" y="430" width="12" height="12" fill="#e8f4f8" stroke="#1a1a2e" stroke-width="1"/>
  <text x="50" y="442" class="flow">External Entity</text>
  <rect x="160" y="430" width="12" height="12" fill="#f5e6d3" stroke="#d4af37" stroke-width="1"/>
  <text x="180" y="442" class="flow">Process (System)</text>
  <line x1="290" y1="436" x2="330" y2="436" stroke="#800020" stroke-width="2"/>
  <text x="340" y="442" class="flow">Data Flow</text>
</svg>'''

# ==================== DFD LEVEL 1 ====================
dfd1 = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 750" width="1000" height="750">
  <defs>
    <style>
      .title { font: bold 20px Times New Roman; fill: #1a1a2e; }
      .subtitle { font: 14px Times New Roman; fill: #666; }
      .entity { font: bold 14px Times New Roman; fill: #1a1a2e; }
      .entity-label { font: 11px Times New Roman; fill: #555; }
      .process { font: bold 13px Times New Roman; fill: #1a1a2e; }
      .process-sub { font: 11px Times New Roman; fill: #555; }
      .flow { font: 11px Times New Roman; fill: #800020; }
      .store { font: bold 13px Times New Roman; fill: #1a1a2e; }
    </style>
    <marker id="arrow" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0,0 L10,5 L0,10 Z" fill="#800020"/>
    </marker>
  </defs>

  <text x="500" y="35" text-anchor="middle" class="title">Data Flow Diagram (Level 1)</text>
  <text x="500" y="55" text-anchor="middle" class="subtitle">AETERNITAS - Detailed Process View</text>

  <!-- External Entities -->
  <rect x="30" y="300" width="140" height="80" rx="5" ry="5" fill="#e8f4f8" stroke="#1a1a2e" stroke-width="2"/>
  <text x="100" y="340" text-anchor="middle" class="entity">Customer</text>
  <text x="100" y="358" text-anchor="middle" class="entity-label">(End User)</text>

  <rect x="30" y="580" width="140" height="80" rx="5" ry="5" fill="#e8f4f8" stroke="#1a1a2e" stroke-width="2"/>
  <text x="100" y="620" text-anchor="middle" class="entity">Admin</text>
  <text x="100" y="638" text-anchor="middle" class="entity-label">(Manager)</text>

  <rect x="830" y="430" width="130" height="80" rx="5" ry="5" fill="#e8f4f8" stroke="#1a1a2e" stroke-width="2"/>
  <text x="895" y="470" text-anchor="middle" class="entity">Razorpay</text>
  <text x="895" y="488" text-anchor="middle" class="entity-label">(Payment)</text>

  <!-- Processes -->
  <rect x="240" y="160" width="160" height="70" rx="8" ry="8" fill="#f5e6d3" stroke="#d4af37" stroke-width="2"/>
  <text x="320" y="190" text-anchor="middle" class="process">1. Authentication</text>
  <text x="320" y="210" text-anchor="middle" class="process-sub">Register / Login / JWT</text>

  <rect x="460" y="160" width="160" height="70" rx="8" ry="8" fill="#f5e6d3" stroke="#d4af37" stroke-width="2"/>
  <text x="540" y="190" text-anchor="middle" class="process">2. Product Catalog</text>
  <text x="540" y="210" text-anchor="middle" class="process-sub">Browse / Search / Filter</text>

  <rect x="240" y="290" width="160" height="70" rx="8" ry="8" fill="#f5e6d3" stroke="#d4af37" stroke-width="2"/>
  <text x="320" y="318" text-anchor="middle" class="process">3. Cart Management</text>
  <text x="320" y="340" text-anchor="middle" class="process-sub">Add / Update / Remove</text>

  <rect x="460" y="290" width="160" height="70" rx="8" ry="8" fill="#f5e6d3" stroke="#d4af37" stroke-width="2"/>
  <text x="540" y="318" text-anchor="middle" class="process">4. Checkout</text>
  <text x="540" y="340" text-anchor="middle" class="process-sub">Shipping / Payment / Review</text>

  <rect x="460" y="420" width="160" height="70" rx="8" ry="8" fill="#f5e6d3" stroke="#d4af37" stroke-width="2"/>
  <text x="540" y="448" text-anchor="middle" class="process">5. Payment</text>
  <text x="540" y="468" text-anchor="middle" class="process-sub">Razorpay Integration</text>

  <rect x="240" y="420" width="160" height="70" rx="8" ry="8" fill="#f5e6d3" stroke="#d4af37" stroke-width="2"/>
  <text x="320" y="448" text-anchor="middle" class="process">6. Order Management</text>
  <text x="320" y="468" text-anchor="middle" class="process-sub">Track / Status / Deliver</text>

  <rect x="240" y="550" width="160" height="70" rx="8" ry="8" fill="#f5e6d3" stroke="#d4af37" stroke-width="2"/>
  <text x="320" y="578" text-anchor="middle" class="process">7. Admin Dashboard</text>
  <text x="320" y="598" text-anchor="middle" class="process-sub">Analytics / CRUD</text>

  <rect x="460" y="550" width="160" height="70" rx="8" ry="8" fill="#f5e6d3" stroke="#d4af37" stroke-width="2"/>
  <text x="540" y="578" text-anchor="middle" class="process">8. Reviews</text>
  <text x="540" y="598" text-anchor="middle" class="process-sub">Rate / Comment</text>

  <!-- Data Stores -->
  <rect x="700" y="170" width="120" height="50" rx="3" ry="3" fill="#f0ebe3" stroke="#1a1a2e" stroke-width="1.5" stroke-dasharray="4"/>
  <text x="760" y="196" text-anchor="middle" class="store">Users DB</text>

  <rect x="700" y="270" width="120" height="50" rx="3" ry="3" fill="#f0ebe3" stroke="#1a1a2e" stroke-width="1.5" stroke-dasharray="4"/>
  <text x="760" y="298" text-anchor="middle" class="store">Products DB</text>

  <rect x="700" y="370" width="120" height="50" rx="3" ry="3" fill="#f0ebe3" stroke="#1a1a2e" stroke-width="1.5" stroke-dasharray="4"/>
  <text x="760" y="396" text-anchor="middle" class="store">Orders DB</text>

  <rect x="700" y="470" width="120" height="50" rx="3" ry="3" fill="#f0ebe3" stroke="#1a1a2e" stroke-width="1.5" stroke-dasharray="4"/>
  <text x="760" y="498" text-anchor="middle" class="store">Reviews DB</text>

  <!-- Flows: Customer -> Auth -->
  <path d="M170,320 L240,195" stroke="#800020" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="200" y="250" class="flow">credentials</text>
  <path d="M240,320 L170,340" stroke="#800020" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="200" y="350" class="flow">token</text>

  <!-- Process interconnections -->
  <path d="M400,195 L460,195" stroke="#800020" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="430" y="188" class="flow">product request</text>
  <path d="M400,325 L460,325" stroke="#800020" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="430" y="318" class="flow">cart items</text>
  <path d="M400,455 L460,455" stroke="#800020" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="430" y="448" class="flow">order data</text>

  <!-- Process -> Store flows -->
  <path d="M620,195 L700,195" stroke="#800020" stroke-width="1.5" marker-end="url(#arrow)"/>
  <path d="M620,325 L700,325" stroke="#800020" stroke-width="1.5" marker-end="url(#arrow)"/>
  <path d="M620,455 L700,455" stroke="#800020" stroke-width="1.5" marker-end="url(#arrow)"/>

  <!-- Checkout -> Payment -->
  <path d="M540,360 L540,420" stroke="#800020" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="550" y="395" class="flow">pay</text>

  <!-- Payment -> Razorpay -->
  <path d="M620,455 L830,470" stroke="#800020" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="720" y="462" class="flow">redirect</text>
  <path d="M830,450 L620,435" stroke="#800020" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="720" y="445" class="flow">callback</text>

  <!-- Admin -> Admin Dashboard -->
  <path d="M170,620 L240,585" stroke="#800020" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="200" y="605" class="flow">manage</text>

  <!-- Legend -->
  <rect x="30" y="680" width="12" height="12" fill="#e8f4f8" stroke="#1a1a2e" stroke-width="1"/>
  <text x="48" y="692" font-size="11" font-family="Times New Roman" fill="#800020">External Entity</text>
  <rect x="180" y="680" width="12" height="12" fill="#f5e6d3" stroke="#d4af37" stroke-width="1"/>
  <text x="198" y="692" font-size="11" font-family="Times New Roman" fill="#800020">Process</text>
  <rect x="310" y="680" width="12" height="12" fill="#f0ebe3" stroke="#1a1a2e" stroke-width="1" stroke-dasharray="3"/>
  <text x="328" y="692" font-size="11" font-family="Times New Roman" fill="#800020">Data Store (MongoDB)</text>
  <line x1="470" y1="686" x2="510" y2="686" stroke="#800020" stroke-width="1.5"/>
  <text x="518" y="692" font-size="11" font-family="Times New Roman" fill="#800020">Data Flow</text>
</svg>'''

# ==================== UML CLASS DIAGRAM ====================
uml = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 750" width="1000" height="750">
  <defs>
    <style>
      .title { font: bold 20px Times New Roman; fill: #1a1a2e; }
      .class-name { font: bold 14px Times New Roman; fill: #fff; }
      .attr { font: 11px Consolas; fill: #1a1a2e; }
      .method { font: 11px Consolas; fill: #800020; }
      .rel { font: 11px Times New Roman; fill: #555; }
    </style>
  </defs>

  <text x="500" y="35" text-anchor="middle" class="title">UML Class Diagram</text>
  <text x="500" y="55" text-anchor="middle" font="14px Times New Roman" fill="#666">AETERNITAS - System Classes and Relationships</text>

  <!-- ============ CLASS: User ============ -->
  <g transform="translate(40,80)">
    <rect x="0" y="0" width="220" height="30" rx="3" ry="3" fill="#1a1a2e"/>
    <text x="110" y="20" text-anchor="middle" class="class-name">User</text>
    <rect x="0" y="30" width="220" height="120" fill="#f9f6f0" stroke="#1a1a2e" stroke-width="1.5"/>
    <text x="8" y="48" class="attr">- name: String</text>
    <text x="8" y="64" class="attr">- email: String</text>
    <text x="8" y="80" class="attr">- password: String</text>
    <text x="8" y="96" class="attr">- isAdmin: Boolean</text>
    <text x="8" y="112" class="attr">- address: Object</text>
    <text x="8" y="130" class="attr">- phone: String</text>
    <line x1="0" y1="138" x2="220" y2="138" stroke="#1a1a2e" stroke-width="1"/>
    <text x="8" y="153" class="method">+ login() : Token</text>
    <text x="8" y="169" class="method">+ register() : User</text>
    <text x="8" y="185" class="method">+ updateProfile() : User</text>
    <rect x="0" y="138" width="220" height="55" fill="#fdf6ec" stroke="#1a1a2e" stroke-width="1.5"/>
  </g>

  <!-- ============ CLASS: Product ============ -->
  <g transform="translate(390,80)">
    <rect x="0" y="0" width="240" height="30" rx="3" ry="3" fill="#1a1a2e"/>
    <text x="120" y="20" text-anchor="middle" class="class-name">Product</text>
    <rect x="0" y="30" width="240" height="140" fill="#f9f6f0" stroke="#1a1a2e" stroke-width="1.5"/>
    <text x="8" y="48" class="attr">- name: String</text>
    <text x="8" y="64" class="attr">- category: ObjectId</text>
    <text x="8" y="80" class="attr">- images: String[]</text>
    <text x="8" y="96" class="attr">- price: Number</text>
    <text x="8" y="112" class="attr">- metal: String</text>
    <text x="8" y="128" class="attr">- purity: String</text>
    <text x="8" y="144" class="attr">- rating: Number</text>
    <text x="8" y="160" class="attr">- stock: Number</text>
    <line x1="0" y1="168" x2="240" y2="168" stroke="#1a1a2e" stroke-width="1"/>
    <rect x="0" y="168" width="240" height="40" fill="#fdf6ec" stroke="#1a1a2e" stroke-width="1.5"/>
    <text x="8" y="185" class="method">+ create() : Product</text>
    <text x="8" y="201" class="method">+ update() : Product</text>
  </g>

  <!-- ============ CLASS: Order ============ -->
  <g transform="translate(720,80)">
    <rect x="0" y="0" width="230" height="30" rx="3" ry="3" fill="#1a1a2e"/>
    <text x="115" y="20" text-anchor="middle" class="class-name">Order</text>
    <rect x="0" y="30" width="230" height="130" fill="#f9f6f0" stroke="#1a1a2e" stroke-width="1.5"/>
    <text x="8" y="48" class="attr">- user: ObjectId</text>
    <text x="8" y="64" class="attr">- orderItems: Array</text>
    <text x="8" y="80" class="attr">- totalPrice: Number</text>
    <text x="8" y="96" class="attr">- isPaid: Boolean</text>
    <text x="8" y="112" class="attr">- isDelivered: Boolean</text>
    <text x="8" y="128" class="attr">- status: String</text>
    <line x1="0" y1="136" x2="230" y2="136" stroke="#1a1a2e" stroke-width="1"/>
    <rect x="0" y="158" width="230" height="25" fill="#fdf6ec" stroke="#1a1a2e" stroke-width="1.5"/>
    <text x="8" y="175" class="method">+ placeOrder() : Order</text>
  </g>

  <!-- ============ CLASS: Cart ============ -->
  <g transform="translate(40,380)">
    <rect x="0" y="0" width="200" height="30" rx="3" ry="3" fill="#1a1a2e"/>
    <text x="100" y="20" text-anchor="middle" class="class-name">Cart</text>
    <rect x="0" y="30" width="200" height="95" fill="#f9f6f0" stroke="#1a1a2e" stroke-width="1.5"/>
    <text x="8" y="48" class="attr">- user: ObjectId</text>
    <text x="8" y="64" class="attr">- items: CartItem[]</text>
    <line x1="0" y1="110" x2="200" y2="110" stroke="#1a1a2e" stroke-width="1"/>
    <rect x="0" y="125" width="200" height="40" fill="#fdf6ec" stroke="#1a1a2e" stroke-width="1.5"/>
    <text x="8" y="142" class="method">+ addItem() : void</text>
    <text x="8" y="158" class="method">+ removeItem() : void</text>
  </g>

  <!-- ============ CLASS: Review ============ -->
  <g transform="translate(720,380)">
    <rect x="0" y="0" width="200" height="30" rx="3" ry="3" fill="#1a1a2e"/>
    <text x="100" y="20" text-anchor="middle" class="class-name">Review</text>
    <rect x="0" y="30" width="200" height="95" fill="#f9f6f0" stroke="#1a1a2e" stroke-width="1.5"/>
    <text x="8" y="48" class="attr">- user: ObjectId</text>
    <text x="8" y="64" class="attr">- product: ObjectId</text>
    <text x="8" y="80" class="attr">- rating: Number</text>
    <text x="8" y="96" class="attr">- comment: String</text>
    <line x1="0" y1="110" x2="200" y2="110" stroke="#1a1a2e" stroke-width="1"/>
    <rect x="0" y="125" width="200" height="25" fill="#fdf6ec" stroke="#1a1a2e" stroke-width="1.5"/>
    <text x="8" y="142" class="method">+ createReview() : Review</text>
  </g>

  <!-- ============ CLASS: Category ============ -->
  <g transform="translate(390,420)">
    <rect x="0" y="0" width="200" height="30" rx="3" ry="3" fill="#1a1a2e"/>
    <text x="100" y="20" text-anchor="middle" class="class-name">Category</text>
    <rect x="0" y="30" width="200" height="75" fill="#f9f6f0" stroke="#1a1a2e" stroke-width="1.5"/>
    <text x="8" y="48" class="attr">- name: String</text>
    <text x="8" y="64" class="attr">- slug: String</text>
    <text x="8" y="80" class="attr">- image: String</text>
    <line x1="0" y1="90" x2="200" y2="90" stroke="#1a1a2e" stroke-width="1"/>
    <rect x="0" y="105" width="200" height="25" fill="#fdf6ec" stroke="#1a1a2e" stroke-width="1.5"/>
    <text x="8" y="122" class="method">+ getCategories() : []</text>
  </g>

  <!-- ============ Relationships ============ -->
  <!-- User to Cart -->
  <line x1="240" y1="430" x2="280" y2="430" stroke="#1a1a2e" stroke-width="1.5"/>
  <line x1="280" y1="430" x2="280" y2="435" stroke="#1a1a2e" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="260" y="420" class="rel">1</text>
  <text x="290" y="420" class="rel">1</text>

  <!-- User to Order -->
  <line x1="260" y1="380" x2="720" y2="210" stroke="#1a1a2e" stroke-width="1.5" stroke-dasharray="6,3"/>
  <text x="480" y="290" class="rel">1 : places : *</text>

  <!-- User to Review -->
  <line x1="240" y1="420" x2="720" y2="430" stroke="#1a1a2e" stroke-width="1.5"/>
  <text x="480" y="415" class="rel">1 : writes : *</text>

  <!-- Product to Category -->
  <line x1="390" y1="300" x2="390" y2="420" stroke="#1a1a2e" stroke-width="1.5"/>
  <text x="370" y="370" class="rel">* belongs to 1</text>

  <!-- Product to Review -->
  <line x1="630" y1="250" x2="720" y2="430" stroke="#1a1a2e" stroke-width="1.5" stroke-dasharray="6,3"/>
  <text x="650" y="340" class="rel">1 : has : *</text>

  <!-- Order to Product -->
  <line x1="720" y1="210" x2="630" y2="300" stroke="#1a1a2e" stroke-width="1.5" stroke-dasharray="3,3"/>
  <text x="630" y="270" class="rel">* contains *</text>

  <!-- Legend -->
  <g transform="translate(40,580)">
    <rect x="0" y="0" width="900" height="80" fill="#fafafa" stroke="#ccc" stroke-width="1" rx="5"/>
    <text x="450" y="20" text-anchor="middle" font="bold 14px Times New Roman" fill="#1a1a2e">Legend</text>
    <rect x="30" y="35" width="12" height="12" fill="#1a1a2e"/>
    <text x="48" y="46" font="12px Times New Roman">Class</text>
    <line x1="130" y1="42" x2="180" y2="42" stroke="#1a1a2e" stroke-width="1.5"/>
    <text x="188" y="46" font="12px Times New Roman">Association</text>
    <line x1="320" y1="42" x2="370" y2="42" stroke="#1a1a2e" stroke-width="1.5" stroke-dasharray="6,3"/>
    <text x="378" y="46" font="12px Times New Roman">Dependency</text>
    <line x1="520" y1="42" x2="570" y2="42" stroke="#1a1a2e" stroke-width="1.5" stroke-dasharray="3,3"/>
    <text x="578" y="46" font="12px Times New Roman">Aggregation</text>
    <text x="30" y="68" font="11px Consolas" fill="#1a1a2e">- attribute : Type</text>
    <text x="200" y="68" font="11px Consolas" fill="#800020">+ method() : Return</text>
  </g>
</svg>'''

# ==================== AGILE MODEL ====================
agile = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 750" width="900" height="750">
  <defs>
    <style>
      .title { font: bold 22px Times New Roman; fill: #1a1a2e; }
      .subtitle { font: 14px Times New Roman; fill: #666; }
      .phase-title { font: bold 15px Times New Roman; fill: #fff; }
      .phase-desc { font: 11px Times New Roman; fill: #eee; }
      .center-title { font: bold 20px Times New Roman; fill: #d4af37; }
      .center-sub { font: 13px Times New Roman; fill: #ccc; }
      .arrow-text { font: 11px Times New Roman; fill: #800020; font-weight: bold; }
    </style>
  </defs>

  <text x="450" y="35" text-anchor="middle" class="title">Agile Software Development Model</text>
  <text x="450" y="58" text-anchor="middle" class="subtitle">Iterative Development Lifecycle for AETERNITAS Platform</text>

  <!-- Center circle -->
  <circle cx="450" cy="400" r="80" fill="#1a1a2e" stroke="#d4af37" stroke-width="3"/>
  <text x="450" y="390" text-anchor="middle" class="center-title">AGILE</text>
  <text x="450" y="410" text-anchor="middle" class="center-title">SPRINTS</text>
  <text x="450" y="430" text-anchor="middle" class="center-sub">1-2 Week Cycles</text>

  <!-- Phase 1: Requirements - Top -->
  <path d="M450,110 Q450,80 450,80 L450,80 Q450,50 420,60 L380,80 L380,150" fill="none" stroke="#800020" stroke-width="2"/>
  <rect x="300" y="80" width="160" height="60" rx="8" ry="8" fill="#800020"/>
  <text x="380" y="105" text-anchor="middle" class="phase-title">1. Requirements</text>
  <text x="380" y="125" text-anchor="middle" class="phase-desc">User needs &amp; Feature definition</text>

  <!-- Phase 2: Planning - Top Right -->
  <path d="M590,130 Q660,160 660,160 Q700,180 680,200 L620,220" fill="none" stroke="#800020" stroke-width="2"/>
  <rect x="580" y="100" width="200" height="60" rx="8" ry="8" fill="#a0002a"/>
  <text x="680" y="125" text-anchor="middle" class="phase-title">2. Planning</text>
  <text x="680" y="145" text-anchor="middle" class="phase-desc">Sprint planning &amp; Task allocation</text>

  <!-- Phase 3: Design - Right -->
  <path d="M650,300 Q720,330 720,330 Q750,350 730,370 L670,380" fill="none" stroke="#800020" stroke-width="2"/>
  <rect x="620" y="270" width="200" height="60" rx="8" ry="8" fill="#800020"/>
  <text x="720" y="295" text-anchor="middle" class="phase-title">3. Design</text>
  <text x="720" y="315" text-anchor="middle" class="phase-desc">Architecture &amp; UI/UX Design</text>

  <!-- Phase 4: Implementation - Bottom Right -->
  <path d="M580,520 Q660,560 660,560 Q700,580 680,600 L620,580" fill="none" stroke="#800020" stroke-width="2"/>
  <rect x="540" y="530" width="200" height="60" rx="8" ry="8" fill="#a0002a"/>
  <text x="640" y="555" text-anchor="middle" class="phase-title">4. Implementation</text>
  <text x="640" y="575" text-anchor="middle" class="phase-desc">Coding &amp; Module Development</text>

  <!-- Phase 5: Testing - Bottom -->
  <path d="M380,680 Q380,710 380,710 Q380,730 420,720 L420,660" fill="none" stroke="#800020" stroke-width="2"/>
  <rect x="280" y="650" width="200" height="60" rx="8" ry="8" fill="#800020"/>
  <text x="380" y="675" text-anchor="middle" class="phase-title">5. Testing</text>
  <text x="380" y="695" text-anchor="middle" class="phase-desc">Unit &amp; Integration Testing</text>

  <!-- Phase 6: Deployment - Bottom Left -->
  <path d="M130,540 Q60,560 60,560 Q30,570 50,590 L110,580" fill="none" stroke="#800020" stroke-width="2"/>
  <rect x="20" y="530" width="180" height="60" rx="8" ry="8" fill="#a0002a"/>
  <text x="110" y="555" text-anchor="middle" class="phase-title">6. Deployment</text>
  <text x="110" y="575" text-anchor="middle" class="phase-desc">Cloud Hosting &amp; Launch</text>

  <!-- Phase 7: Maintenance - Left -->
  <path d="M160,300 Q90,310 90,310 Q50,320 70,340 L130,350" fill="none" stroke="#800020" stroke-width="2"/>
  <rect x="20" y="270" width="190" height="60" rx="8" ry="8" fill="#800020"/>
  <text x="115" y="295" text-anchor="middle" class="phase-title">7. Maintenance</text>
  <text x="115" y="315" text-anchor="middle" class="phase-desc">Bug fixes &amp; Feature updates</text>

  <!-- Connecting Arrows around center -->
  <!-- Requirements -> Planning -->
  <path d="M460,140 Q540,140 580,140" stroke="#d4af37" stroke-width="2" fill="none" marker-end="url(#goldarrow)"/>
  <text x="520" y="133" text-anchor="middle" class="arrow-text">Sprint Backlog</text>

  <!-- Planning -> Design -->
  <path d="M680,160 Q700,220 700,270" stroke="#d4af37" stroke-width="2" fill="none" marker-end="url(#goldarrow)"/>

  <!-- Design -> Implementation -->
  <path d="M660,330 Q660,430 640,530" stroke="#d4af37" stroke-width="2" fill="none" marker-end="url(#goldarrow)"/>

  <!-- Implementation -> Testing -->
  <path d="M540,560 Q460,580 420,650" stroke="#d4af37" stroke-width="2" fill="none" marker-end="url(#goldarrow)"/>

  <!-- Testing -> Deployment -->
  <path d="M380,650 Q300,600 200,560" stroke="#d4af37" stroke-width="2" fill="none" marker-end="url(#goldarrow)"/>

  <!-- Deployment -> Maintenance -->
  <path d="M110,530 Q110,450 115,330" stroke="#d4af37" stroke-width="2" fill="none" marker-end="url(#goldarrow)"/>

  <!-- Maintenance to Requirements (Feedback Loop) -->
  <path d="M210,300 Q250,220 300,140" stroke="#d4af37" stroke-width="2" stroke-dasharray="5,3" fill="none" marker-end="url(#goldarrow)"/>
  <text x="220" y="220" class="arrow-text">Feedback &amp; Iteration</text>

  <!-- Arrow marker -->
  <defs>
    <marker id="goldarrow" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0,0 L10,5 L0,10 Z" fill="#d4af37"/>
    </marker>
  </defs>

  <!-- Details section -->
  <g transform="translate(40,100)">
    <rect x="0" y="0" width="200" height="50" rx="5" fill="#fafafa" stroke="#ddd" stroke-width="1"/>
    <text x="10" y="18" font="bold 11px Times New Roman">Key Agile Practices:</text>
    <text x="10" y="34" font="11px Times New Roman" fill="#555">Daily Stand-ups, Sprint Reviews</text>
    <text x="10" y="46" font="11px Times New Roman" fill="#555">Retrospectives, Continuous Testing</text>
  </g>
</svg>'''

files = {
    'dfd_level0.svg': dfd0,
    'dfd_level1.svg': dfd1,
    'uml_class_diagram.svg': uml,
    'agile_model.svg': agile,
}

for name, content in files.items():
    path = os.path.join(OUT, name)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Generated: {name}')

print(f'\nAll diagrams saved to: {OUT}')
