import os

svg = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 700" width="1000" height="700">
  <defs>
    <style>
      .title { font: bold 22px Times New Roman; fill: #1a1a2e; }
      .subtitle { font: 13px Times New Roman; fill: #666; }
      .layer-label { font: bold 14px Times New Roman; fill: #fff; }
      .comp-name { font: bold 13px Times New Roman; fill: #1a1a2e; }
      .comp-desc { font: 10px Times New Roman; fill: #555; }
      .ext-name { font: bold 13px Times New Roman; fill: #fff; }
      .flow-label { font: 10px Times New Roman; fill: #800020; font-weight: bold; }
      .user-label { font: bold 15px Times New Roman; fill: #1a1a2e; }
    </style>
    <marker id="arrow" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0,0 L10,5 L0,10 Z" fill="#d4af37"/>
    </marker>
    <marker id="arrow2" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0,0 L10,5 L0,10 Z" fill="#800020"/>
    </marker>
  </defs>

  <text x="500" y="35" text-anchor="middle" class="title">System Architecture Diagram</text>
  <text x="500" y="55" text-anchor="middle" class="subtitle">AETERNITAS - Luxury Jewellery E-Commerce Platform</text>

  <!-- Users (Left) -->
  <rect x="30" y="280" width="140" height="60" rx="8" ry="8" fill="#e8f4f8" stroke="#1a1a2e" stroke-width="2"/>
  <text x="100" y="308" text-anchor="middle" class="user-label">Customer</text>
  <text x="100" y="325" text-anchor="middle" class="comp-desc">(Browser / Mobile)</text>

  <rect x="30" y="370" width="140" height="60" rx="8" ry="8" fill="#e8f4f8" stroke="#1a1a2e" stroke-width="2"/>
  <text x="100" y="398" text-anchor="middle" class="user-label">Admin</text>
  <text x="100" y="415" text-anchor="middle" class="comp-desc">(Dashboard)</text>

  <!-- FRONTEND Layer -->
  <rect x="220" y="80" width="240" height="480" rx="10" ry="10" fill="#faf6f0" stroke="#d4af37" stroke-width="2.5"/>
  <rect x="220" y="80" width="240" height="35" rx="10" ry="10" fill="#d4af37" stroke="#d4af37" stroke-width="2.5"/>
  <text x="340" y="103" text-anchor="middle" class="layer-label">FRONTEND (Presentation Layer)</text>

  <rect x="240" y="130" width="200" height="50" rx="6" ry="6" fill="#fff" stroke="#c0a060" stroke-width="1.5"/>
  <text x="340" y="153" text-anchor="middle" class="comp-name">React.js + Vite</text>
  <text x="340" y="168" text-anchor="middle" class="comp-desc">UI Components &amp; Routing</text>

  <rect x="240" y="195" width="200" height="50" rx="6" ry="6" fill="#fff" stroke="#c0a060" stroke-width="1.5"/>
  <text x="340" y="218" text-anchor="middle" class="comp-name">Redux Toolkit</text>
  <text x="340" y="233" text-anchor="middle" class="comp-desc">State Management</text>

  <rect x="240" y="260" width="200" height="50" rx="6" ry="6" fill="#fff" stroke="#c0a060" stroke-width="1.5"/>
  <text x="340" y="283" text-anchor="middle" class="comp-name">Tailwind CSS</text>
  <text x="340" y="298" text-anchor="middle" class="comp-desc">Styling &amp; Responsive Design</text>

  <rect x="240" y="325" width="200" height="50" rx="6" ry="6" fill="#fff" stroke="#c0a060" stroke-width="1.5"/>
  <text x="340" y="348" text-anchor="middle" class="comp-name">Framer Motion</text>
  <text x="340" y="363" text-anchor="middle" class="comp-desc">Animations &amp; Transitions</text>

  <rect x="240" y="390" width="200" height="50" rx="6" ry="6" fill="#fff" stroke="#c0a060" stroke-width="1.5"/>
  <text x="340" y="413" text-anchor="middle" class="comp-name">Axios</text>
  <text x="340" y="428" text-anchor="middle" class="comp-desc">HTTP Client / API Calls</text>

  <rect x="240" y="455" width="200" height="50" rx="6" ry="6" fill="#fff" stroke="#c0a060" stroke-width="1.5"/>
  <text x="340" y="478" text-anchor="middle" class="comp-name">React Router</text>
  <text x="340" y="493" text-anchor="middle" class="comp-desc">Client-side Navigation</text>

  <!-- BACKEND Layer -->
  <rect x="510" y="80" width="240" height="480" rx="10" ry="10" fill="#f5e6d3" stroke="#800020" stroke-width="2.5"/>
  <rect x="510" y="80" width="240" height="35" rx="10" ry="10" fill="#800020" stroke="#800020" stroke-width="2.5"/>
  <text x="630" y="103" text-anchor="middle" class="layer-label">BACKEND (Application Layer)</text>

  <rect x="530" y="130" width="200" height="50" rx="6" ry="6" fill="#fff" stroke="#800020" stroke-width="1.5"/>
  <text x="630" y="153" text-anchor="middle" class="comp-name">Node.js + Express.js</text>
  <text x="630" y="168" text-anchor="middle" class="comp-desc">REST API Server</text>

  <rect x="530" y="195" width="200" height="50" rx="6" ry="6" fill="#fff" stroke="#800020" stroke-width="1.5"/>
  <text x="630" y="218" text-anchor="middle" class="comp-name">JWT + bcrypt</text>
  <text x="630" y="233" text-anchor="middle" class="comp-desc">Authentication</text>

  <rect x="530" y="260" width="200" height="50" rx="6" ry="6" fill="#fff" stroke="#800020" stroke-width="1.5"/>
  <text x="630" y="283" text-anchor="middle" class="comp-name">Controllers</text>
  <text x="630" y="298" text-anchor="middle" class="comp-desc">Business Logic Layer</text>

  <rect x="530" y="325" width="200" height="50" rx="6" ry="6" fill="#fff" stroke="#800020" stroke-width="1.5"/>
  <text x="630" y="348" text-anchor="middle" class="comp-name">Models (Mongoose)</text>
  <text x="630" y="363" text-anchor="middle" class="comp-desc">Data Schema &amp; Validation</text>

  <rect x="530" y="390" width="200" height="50" rx="6" ry="6" fill="#fff" stroke="#800020" stroke-width="1.5"/>
  <text x="630" y="413" text-anchor="middle" class="comp-name">Middleware</text>
  <text x="630" y="428" text-anchor="middle" class="comp-desc">auth / admin / errorHandler</text>

  <rect x="530" y="455" width="200" height="50" rx="6" ry="6" fill="#fff" stroke="#800020" stroke-width="1.5"/>
  <text x="630" y="478" text-anchor="middle" class="comp-name">Razorpay SDK</text>
  <text x="630" y="493" text-anchor="middle" class="comp-desc">Payment Integration</text>

  <!-- DATA / EXTERNAL Layer -->
  <rect x="800" y="100" width="180" height="220" rx="10" ry="10" fill="#f0ebe3" stroke="#1a1a2e" stroke-width="2"/>
  <rect x="800" y="100" width="180" height="35" rx="10" ry="10" fill="#1a1a2e" stroke="#1a1a2e" stroke-width="2"/>
  <text x="890" y="123" text-anchor="middle" class="layer-label" fill="#fff">DATA LAYER</text>

  <rect x="815" y="150" width="150" height="40" rx="5" ry="5" fill="#fff" stroke="#1a1a2e" stroke-width="1"/>
  <text x="890" y="172" text-anchor="middle" class="comp-name">MongoDB</text>
  <text x="890" y="185" text-anchor="middle" class="comp-desc">Primary Database</text>

  <rect x="815" y="200" width="150" height="40" rx="5" ry="5" fill="#fff" stroke="#1a1a2e" stroke-width="1"/>
  <text x="890" y="222" text-anchor="middle" class="comp-name">Cloudinary</text>
  <text x="890" y="235" text-anchor="middle" class="comp-desc">Image Storage</text>

  <rect x="815" y="250" width="150" height="40" rx="5" ry="5" fill="#fff" stroke="#1a1a2e" stroke-width="1"/>
  <text x="890" y="272" text-anchor="middle" class="comp-name">Razorpay</text>
  <text x="890" y="285" text-anchor="middle" class="comp-desc">Payment Gateway</text>

  <!-- Arrows: Customer to Frontend -->
  <path d="M170,310 L220,310" stroke="#d4af37" stroke-width="2.5" marker-end="url(#arrow)"/>
  <path d="M220,340 L170,340" stroke="#d4af37" stroke-width="2.5" marker-end="url(#arrow)"/>
  <text x="195" y="302" text-anchor="middle" class="flow-label">HTTP Requests</text>
  <text x="195" y="353" text-anchor="middle" class="flow-label">JSON Response</text>

  <!-- Arrows: Admin to Frontend -->
  <path d="M170,400 L220,400" stroke="#800020" stroke-width="2" marker-end="url(#arrow2)"/>
  <path d="M220,430 L170,430" stroke="#800020" stroke-width="2" marker-end="url(#arrow2)"/>

  <!-- Arrows: Frontend to Backend -->
  <path d="M460,300 L510,300" stroke="#d4af37" stroke-width="2.5" marker-end="url(#arrow)"/>
  <path d="M510,330 L460,330" stroke="#d4af37" stroke-width="2.5" marker-end="url(#arrow)"/>
  <text x="485" y="292" text-anchor="middle" class="flow-label">API Calls (REST)</text>
  <text x="485" y="343" text-anchor="middle" class="flow-label">JSON Data</text>

  <!-- Arrows: Backend to Data -->
  <path d="M750,200 L800,200" stroke="#800020" stroke-width="2" marker-end="url(#arrow2)"/>
  <path d="M800,230 L750,230" stroke="#800020" stroke-width="2" marker-end="url(#arrow2)"/>
  <text x="775" y="192" text-anchor="middle" class="flow-label">Read/Write</text>

  <!-- External: Razorpay -->
  <rect x="815" y="340" width="180" height="200" rx="10" ry="10" fill="#e8f4f8" stroke="#1a1a2e" stroke-width="2" stroke-dasharray="5,3"/>
  <rect x="815" y="340" width="180" height="35" rx="10" ry="10" fill="#1a1a2e" stroke="#1a1a2e" stroke-width="2"/>
  <text x="890" y="363" text-anchor="middle" class="layer-label" fill="#fff">EXTERNAL SERVICES</text>

  <rect x="830" y="390" width="150" height="40" rx="5" ry="5" fill="#e0f0e0" stroke="#2a7a2a" stroke-width="1"/>
  <text x="905" y="412" text-anchor="middle" class="comp-name">Razorpay API</text>
  <text x="905" y="425" text-anchor="middle" class="comp-desc">Payment Processing</text>

  <rect x="830" y="440" width="150" height="40" rx="5" ry="5" fill="#e0f0e0" stroke="#2a7a2a" stroke-width="1"/>
  <text x="905" y="462" text-anchor="middle" class="comp-name">Cloudinary API</text>
  <text x="905" y="475" text-anchor="middle" class="comp-desc">Image CDN &amp; Upload</text>

  <rect x="830" y="490" width="150" height="40" rx="5" ry="5" fill="#e0f0e0" stroke="#2a7a2a" stroke-width="1"/>
  <text x="905" y="512" text-anchor="middle" class="comp-name">Gemini AI (Future)</text>
  <text x="905" y="525" text-anchor="middle" class="comp-desc">AI Recommendations</text>

  <!-- Backend to External -->
  <path d="M750,420 L800,420" stroke="#800020" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arrow2)"/>
  <text x="775" y="412" text-anchor="middle" class="flow-label">API calls</text>

  <!-- Legend -->
  <g transform="translate(30,580)">
    <rect x="0" y="0" width="940" height="70" fill="#fafafa" stroke="#ccc" stroke-width="1" rx="5"/>
    <text x="470" y="18" text-anchor="middle" font="bold 13px Times New Roman" fill="#1a1a2e">Legend</text>

    <rect x="30" y="30" width="16" height="16" rx="3" fill="#faf6f0" stroke="#d4af37" stroke-width="2"/>
    <text x="52" y="43" font="11px Times New Roman" fill="#333">Frontend Layer</text>

    <rect x="170" y="30" width="16" height="16" rx="3" fill="#f5e6d3" stroke="#800020" stroke-width="2"/>
    <text x="192" y="43" font="11px Times New Roman" fill="#333">Backend Layer</text>

    <rect x="320" y="30" width="16" height="16" rx="3" fill="#f0ebe3" stroke="#1a1a2e" stroke-width="2"/>
    <text x="342" y="43" font="11px Times New Roman" fill="#333">Data / Storage</text>

    <rect x="470" y="30" width="16" height="16" rx="3" fill="#e8f4f8" stroke="#1a1a2e" stroke-width="2" stroke-dasharray="3,2"/>
    <text x="492" y="43" font="11px Times New Roman" fill="#333">External Service</text>

    <line x1="620" y1="38" x2="650" y2="38" stroke="#d4af37" stroke-width="2.5"/>
    <text x="658" y="43" font="11px Times New Roman" fill="#333">Data Flow</text>

    <line x1="760" y1="38" x2="790" y2="38" stroke="#800020" stroke-width="1.5" stroke-dasharray="4,2"/>
    <text x="798" y="43" font="11px Times New Roman" fill="#333">Async API</text>
  </g>
</svg>'''

out = r'C:\.vscode\1\diagrams'
os.makedirs(out, exist_ok=True)
path = os.path.join(out, 'system_architecture.svg')
with open(path, 'w', encoding='utf-8') as f:
    f.write(svg)
print(f'Generated: system_architecture.svg')
