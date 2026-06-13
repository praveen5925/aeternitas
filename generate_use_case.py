svg = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 750" width="1100" height="750">
  <defs>
    <style>
      .title { font: bold 20px Times New Roman; fill: #1a1a2e; }
      .subtitle { font: 13px Times New Roman; fill: #666; }
      .actor-name { font: bold 14px Times New Roman; fill: #1a1a2e; }
      .actor-label { font: 11px Times New Roman; fill: #555; }
      .uc-label { font: 11px Times New Roman; fill: #1a1a2e; }
      .sys-name { font: bold 15px Times New Roman; fill: #800020; }
      .rel-label { font: 9px Times New Roman; fill: #800020; }
    </style>
  </defs>

  <text x="550" y="30" text-anchor="middle" class="title">Use Case Diagram</text>
  <text x="550" y="50" text-anchor="middle" class="subtitle">AETERNITAS - Luxury Jewellery E-Commerce Platform</text>

  <!-- System Boundary -->
  <rect x="230" y="70" width="620" height="620" rx="15" ry="15" fill="none" stroke="#800020" stroke-width="2.5"/>
  <text x="540" y="95" text-anchor="middle" class="sys-name">AETERNITAS E-Commerce System</text>

  <!-- ============ ACTOR: Customer ============ -->
  <!-- Stick figure -->
  <circle cx="100" cy="180" r="18" fill="none" stroke="#1a1a2e" stroke-width="2"/>
  <line x1="100" y1="198" x2="100" y2="250" stroke="#1a1a2e" stroke-width="2"/>
  <line x1="70" y1="218" x2="130" y2="218" stroke="#1a1a2e" stroke-width="2"/>
  <line x1="100" y1="250" x2="75" y2="290" stroke="#1a1a2e" stroke-width="2"/>
  <line x1="100" y1="250" x2="125" y2="290" stroke="#1a1a2e" stroke-width="2"/>
  <text x="100" y="315" text-anchor="middle" class="actor-name">Customer</text>
  <text x="100" y="330" text-anchor="middle" class="actor-label">(End User)</text>

  <!-- ============ ACTOR: Admin ============ -->
  <circle cx="100" cy="530" r="18" fill="none" stroke="#1a1a2e" stroke-width="2"/>
  <line x1="100" y1="548" x2="100" y2="600" stroke="#1a1a2e" stroke-width="2"/>
  <line x1="70" y1="568" x2="130" y2="568" stroke="#1a1a2e" stroke-width="2"/>
  <line x1="100" y1="600" x2="75" y2="640" stroke="#1a1a2e" stroke-width="2"/>
  <line x1="100" y1="600" x2="125" y2="640" stroke="#1a1a2e" stroke-width="2"/>
  <text x="100" y="665" text-anchor="middle" class="actor-name">Administrator</text>
  <text x="100" y="680" text-anchor="middle" class="actor-label">(Platform Manager)</text>

  <!-- ============ ACTOR: Razorpay ============ -->
  <rect x="870" y="350" width="140" height="50" rx="5" ry="5" fill="#e8f4f8" stroke="#1a1a2e" stroke-width="2"/>
  <text x="940" y="375" text-anchor="middle" class="actor-name">Razorpay</text>
  <text x="940" y="390" text-anchor="middle" class="actor-label">(Payment Gateway)</text>

  <!-- ============ CUSTOMER USE CASES (Top row) ============ -->
  <!-- Row 1: Auth & Browse -->
  <ellipse cx="340" cy="140" rx="70" ry="25" fill="#fdf6ec" stroke="#d4af37" stroke-width="1.5"/>
  <text x="340" y="144" text-anchor="middle" class="uc-label">Register</text>

  <ellipse cx="500" cy="140" rx="65" ry="25" fill="#fdf6ec" stroke="#d4af37" stroke-width="1.5"/>
  <text x="500" y="144" text-anchor="middle" class="uc-label">Login</text>

  <!-- Row 2: Browse & Search -->
  <ellipse cx="340" cy="210" rx="80" ry="25" fill="#fdf6ec" stroke="#d4af37" stroke-width="1.5"/>
  <text x="340" y="214" text-anchor="middle" class="uc-label">Browse Products</text>

  <ellipse cx="500" cy="210" rx="70" ry="25" fill="#fdf6ec" stroke="#d4af37" stroke-width="1.5"/>
  <text x="500" y="214" text-anchor="middle" class="uc-label">View Details</text>

  <ellipse cx="680" cy="210" rx="75" ry="25" fill="#fdf6ec" stroke="#d4af37" stroke-width="1.5"/>
  <text x="680" y="214" text-anchor="middle" class="uc-label">Search / Filter</text>

  <!-- Row 3: Cart -->
  <ellipse cx="320" cy="280" rx="75" ry="25" fill="#fdf6ec" stroke="#d4af37" stroke-width="1.5"/>
  <text x="320" y="284" text-anchor="middle" class="uc-label">Add to Cart</text>

  <ellipse cx="480" cy="280" rx="75" ry="25" fill="#fdf6ec" stroke="#d4af37" stroke-width="1.5"/>
  <text x="480" y="284" text-anchor="middle" class="uc-label">Update Cart</text>

  <ellipse cx="650" cy="280" rx="75" ry="25" fill="#fdf6ec" stroke="#d4af37" stroke-width="1.5"/>
  <text x="650" y="284" text-anchor="middle" class="uc-label">Remove Item</text>

  <!-- Row 4: Checkout & Payment -->
  <ellipse cx="340" cy="350" rx="75" ry="25" fill="#fdf6ec" stroke="#d4af37" stroke-width="1.5"/>
  <text x="340" y="354" text-anchor="middle" class="uc-label">Place Order</text>

  <ellipse cx="520" cy="350" rx="95" ry="25" fill="#fdf6ec" stroke="#d4af37" stroke-width="1.5"/>
  <text x="520" y="354" text-anchor="middle" class="uc-label">Make Payment</text>

  <!-- Row 5: Other -->
  <ellipse cx="340" cy="420" rx="80" ry="25" fill="#fdf6ec" stroke="#d4af37" stroke-width="1.5"/>
  <text x="340" y="424" text-anchor="middle" class="uc-label">Write Review</text>

  <ellipse cx="510" cy="420" rx="75" ry="25" fill="#fdf6ec" stroke="#d4af37" stroke-width="1.5"/>
  <text x="510" y="424" text-anchor="middle" class="uc-label">View Orders</text>

  <ellipse cx="680" cy="420" rx="75" ry="25" fill="#fdf6ec" stroke="#d4af37" stroke-width="1.5"/>
  <text x="680" y="424" text-anchor="middle" class="uc-label">Add to Wishlist</text>

  <!-- ============ ADMIN USE CASES (Bottom row) ============ -->
  <ellipse cx="340" cy="530" rx="90" ry="25" fill="#f5e6d3" stroke="#800020" stroke-width="1.5"/>
  <text x="340" y="534" text-anchor="middle" class="uc-label">Manage Products</text>

  <ellipse cx="500" cy="530" rx="80" ry="25" fill="#f5e6d3" stroke="#800020" stroke-width="1.5"/>
  <text x="500" y="534" text-anchor="middle" class="uc-label">Manage Orders</text>

  <ellipse cx="660" cy="530" rx="75" ry="25" fill="#f5e6d3" stroke="#800020" stroke-width="1.5"/>
  <text x="660" y="534" text-anchor="middle" class="uc-label">View Analytics</text>

  <ellipse cx="340" cy="600" rx="75" ry="25" fill="#f5e6d3" stroke="#800020" stroke-width="1.5"/>
  <text x="340" y="604" text-anchor="middle" class="uc-label">Manage Users</text>

  <ellipse cx="500" cy="600" rx="85" ry="25" fill="#f5e6d3" stroke="#800020" stroke-width="1.5"/>
  <text x="500" y="604" text-anchor="middle" class="uc-label">Manage Coupons</text>

  <ellipse cx="660" cy="600" rx="90" ry="25" fill="#f5e6d3" stroke="#800020" stroke-width="1.5"/>
  <text x="660" y="604" text-anchor="middle" class="uc-label">Update Deliveries</text>

  <!-- ============ RELATIONSHIPS: Customer to Use Cases ============ -->
  <line x1="145" y1="218" x2="270" y2="140" stroke="#d4af37" stroke-width="1.5"/>
  <line x1="145" y1="218" x2="435" y2="140" stroke="#d4af37" stroke-width="1.5"/>

  <line x1="145" y1="230" x2="260" y2="210" stroke="#d4af37" stroke-width="1.5"/>
  <line x1="145" y1="230" x2="430" y2="210" stroke="#d4af37" stroke-width="1.5"/>
  <line x1="145" y1="230" x2="605" y2="210" stroke="#d4af37" stroke-width="1.5"/>

  <line x1="145" y1="250" x2="245" y2="280" stroke="#d4af37" stroke-width="1.5"/>
  <line x1="145" y1="250" x2="405" y2="280" stroke="#d4af37" stroke-width="1.5"/>
  <line x1="145" y1="250" x2="575" y2="280" stroke="#d4af37" stroke-width="1.5"/>

  <line x1="145" y1="260" x2="265" y2="350" stroke="#d4af37" stroke-width="1.5"/>
  <line x1="145" y1="260" x2="425" y2="350" stroke="#d4af37" stroke-width="1.5"/>

  <line x1="145" y1="270" x2="260" y2="420" stroke="#d4af37" stroke-width="1.5"/>
  <line x1="145" y1="270" x2="435" y2="420" stroke="#d4af37" stroke-width="1.5"/>
  <line x1="145" y1="270" x2="605" y2="420" stroke="#d4af37" stroke-width="1.5"/>

  <!-- ============ RELATIONSHIPS: Admin to Use Cases ============ -->
  <line x1="145" y1="568" x2="250" y2="530" stroke="#800020" stroke-width="1.5"/>
  <line x1="145" y1="568" x2="420" y2="530" stroke="#800020" stroke-width="1.5"/>
  <line x1="145" y1="568" x2="585" y2="530" stroke="#800020" stroke-width="1.5"/>

  <line x1="145" y1="580" x2="265" y2="600" stroke="#800020" stroke-width="1.5"/>
  <line x1="145" y1="580" x2="415" y2="600" stroke="#800020" stroke-width="1.5"/>
  <line x1="145" y1="580" x2="570" y2="600" stroke="#800020" stroke-width="1.5"/>

  <!-- ============ RELATIONSHIPS: Payment to Razorpay ============ -->
  <line x1="615" y1="350" x2="870" y2="370" stroke="#1a1a2e" stroke-width="1.5" stroke-dasharray="5,3"/>

  <!-- ============ INCLUDE / EXTEND relationships ============ -->
  <!-- Login includes Register -->
  <path d="M500,165 L500,180 Q500,190 490,190 L410,190 Q400,190 400,180 L400,165" fill="none" stroke="#555" stroke-width="1" stroke-dasharray="3,2"/>
  <text x="450" y="185" text-anchor="middle" class="rel-label">&lt;&lt;include&gt;&gt;</text>

  <!-- Place Order includes Payment -->
  <path d="M415,370 L430,370 Q440,370 440,360 L440,340 Q440,330 430,330 L350,330 Q340,330 340,340 L340,350" fill="none" stroke="#555" stroke-width="1" stroke-dasharray="3,2"/>
  <text x="390" y="340" text-anchor="middle" class="rel-label">&lt;&lt;include&gt;&gt;</text>

  <!-- Payment extends to Razorpay -->
  <path d="M520,375 L520,390 Q520,400 530,400 L800,400" fill="none" stroke="#555" stroke-width="1" stroke-dasharray="3,2"/>
  <text x="660" y="395" text-anchor="middle" class="rel-label">&lt;&lt;uses&gt;&gt;</text>

  <!-- Legend -->
  <g transform="translate(780,470)">
    <rect x="0" y="0" width="250" height="110" fill="#fafafa" stroke="#ccc" stroke-width="1" rx="5"/>
    <text x="125" y="18" text-anchor="middle" font="bold 12px Times New Roman" fill="#1a1a2e">Legend</text>

    <ellipse cx="30" cy="38" rx="25" ry="12" fill="#fdf6ec" stroke="#d4af37" stroke-width="1.5"/>
    <text x="68" y="42" font="10px Times New Roman" fill="#333">Customer Use Case</text>

    <ellipse cx="30" cy="65" rx="25" ry="12" fill="#f5e6d3" stroke="#800020" stroke-width="1.5"/>
    <text x="68" y="69" font="10px Times New Roman" fill="#333">Admin Use Case</text>

    <circle cx="25" cy="93" r="10" fill="none" stroke="#1a1a2e" stroke-width="1.5"/>
    <text x="68" y="97" font="10px Times New Roman" fill="#333">Actor</text>
  </g>
</svg>'''

import os
out = r'C:\.vscode\1\diagrams'
os.makedirs(out, exist_ok=True)
path = os.path.join(out, 'use_case_diagram.svg')
with open(path, 'w', encoding='utf-8') as f:
    f.write(svg)

import xml.etree.ElementTree as ET
ET.parse(path)
print(f'Generated: use_case_diagram.svg (valid XML)')
