from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font('Helvetica', 'I', 8)
            self.set_text_color(130)
            self.cell(0, 8, 'AETERNITAS - Project Explanation', 0, 0, 'C')
            self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(130)
        self.cell(0, 10, f'Page {self.page_no()}/{{nb}}', 0, 0, 'C')

    def title_page(self):
        self.set_font('Helvetica', 'B', 26)
        self.set_text_color(128, 0, 32)
        self.cell(0, 15, 'AETERNITAS', 0, 1, 'C')
        self.set_font('Helvetica', '', 14)
        self.set_text_color(100, 100, 100)
        self.cell(0, 8, 'Luxury Jewellery E-Commerce Platform', 0, 1, 'C')
        self.ln(5)
        self.set_draw_color(212, 175, 55)
        self.set_line_width(1)
        self.line(60, self.get_y(), 150, self.get_y())
        self.ln(10)
        self.set_font('Helvetica', 'B', 16)
        self.set_text_color(26, 26, 46)
        self.cell(0, 10, 'Complete Project Explanation', 0, 1, 'C')
        self.set_font('Helvetica', '', 11)
        self.set_text_color(80, 80, 80)
        self.cell(0, 7, 'Easy-to-understand guide for viva and interviews', 0, 1, 'C')
        self.ln(20)
        self.set_font('Helvetica', '', 10)
        self.set_text_color(120, 120, 120)
        self.cell(0, 6, 'Created for: Praveen', 0, 1, 'C')
        self.cell(0, 6, 'Project: AETERNITAS Jewellery Store', 0, 1, 'C')
        self.cell(0, 6, 'Tech Stack: MERN (MongoDB, Express, React, Node.js)', 0, 1, 'C')

    def h1(self, title):
        self.set_font('Helvetica', 'B', 14)
        self.set_text_color(128, 0, 32)
        self.cell(0, 10, title, 0, 1, 'L')
        self.set_draw_color(212, 175, 55)
        self.set_line_width(0.5)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(3)

    def h2(self, title):
        self.set_font('Helvetica', 'B', 12)
        self.set_text_color(26, 26, 46)
        self.cell(0, 8, title, 0, 1, 'L')
        self.ln(2)

    def para(self, text):
        self.set_font('Helvetica', '', 10)
        self.set_text_color(50, 50, 50)
        self.multi_cell(0, 5.5, text)
        self.ln(3)

    def bullet(self, text, bold_part=''):
        self.set_font('Helvetica', '', 10)
        self.set_text_color(50, 50, 50)
        self.cell(5, 5.5, '-', 0, 0)
        if bold_part:
            self.set_font('Helvetica', 'B', 10)
            self.write(5.5, bold_part + ' ')
            self.set_font('Helvetica', '', 10)
        self.multi_cell(0, 5.5, text)
        self.ln(2)

    def code_block(self, text):
        self.set_fill_color(245, 245, 245)
        self.set_font('Courier', '', 8)
        self.set_text_color(30, 30, 30)
        self.multi_cell(0, 4, text, fill=True)
        self.ln(3)


pdf = PDF()
pdf.alias_nb_pages()
pdf.set_auto_page_break(auto=True, margin=20)
pdf.add_page()

# ─── TITLE PAGE ───
pdf.title_page()

# ─── 1. PROJECT OVERVIEW ───
pdf.add_page()
pdf.h1('1. Project Overview - AETERNITAS')
pdf.para(
    'AETERNITAS is a luxury jewellery e-commerce website. It is a full-stack web application '
    'built using the MERN stack (MongoDB, Express.js, React.js, Node.js). The website allows '
    'users to browse jewellery products (necklaces, rings, earrings, bangles, etc.), add them '
    'to a cart, and place orders with online payment via Razorpay.'
)
pdf.para(
    'The project also has an admin panel where the store owner can add new products, edit existing '
    'products, delete products, view orders, mark orders as delivered, and see dashboard statistics.'
)

pdf.h2('Who can use this website?')
pdf.bullet('Normal Users: Can browse products, register/login, add to cart, wishlist, place orders')
pdf.bullet('Admin Users: Can manage products, view all orders, manage users')
pdf.bullet('Anyone: Can see products without logging in, but need login to buy')

pdf.h2('Tech Stack Used')
pdf.bullet('Frontend: React.js, Redux Toolkit, Tailwind CSS, Framer Motion, Vite')
pdf.bullet('Backend: Node.js, Express.js, MongoDB, Mongoose')
pdf.bullet('Payment: Razorpay (test mode)')
pdf.bullet('Authentication: JWT (JSON Web Tokens)')
pdf.bullet('Hosting: Render.com (backend + frontend together)')
pdf.bullet('Database: MongoDB Atlas (cloud database)')

# ─── 2. IMAGES ───
pdf.add_page()
pdf.h1('2. Images - Kaise aur Kahan Se Lagaye')
pdf.para(
    'Images in this project come from two sources: (1) Online images from Unsplash.com '
    '(free stock photos), and (2) Local images stored in frontend/public/images/ folder.'
)

pdf.h2('A. Online Images (Product Images)')
pdf.para(
    'Product images (necklaces, rings, earrings etc.) are taken from Unsplash.com, '
    'a free stock photo website. These URLs are hardcoded in seed.js file.'
)
pdf.para(
    'When we run "node seed.js", these image URLs are saved in the MongoDB database. '
    'When a user visits the website, the React frontend fetches these URLs from the '
    'Product API and displays them using <img> tags. The browser loads images directly from Unsplash.'
)
pdf.code_block(
    '// Example from seed.js:\n'
    '{ name: "Royal Diamond Necklace",\n'
    '  images: ["https://images.unsplash.com/photo-1599643478518-..."],\n'
    '  ... }'
)
pdf.para(
    'Benefit: Images are not stored on our server. They load directly from Unsplash CDN, '
    'saving server storage and improving loading speed.'
)

pdf.h2('B. Local Images (Website Design Images)')
pdf.para(
    'The hero slider images, category circles, bridal banner, and Instagram section images '
    'are stored locally in frontend/public/images/ folder (img1.jpg to img12.jpg).'
)
pdf.para(
    'They are referenced in code like:'
)
pdf.code_block(
    '// Example from Hero.jsx:\n'
    'style={{ backgroundImage: `url(/images/img1.jpg)` }}'
)
pdf.para(
    'Your assets/ folder contained many personal files (anime wallpapers, etc.) which were '
    'excluded from GitHub via .gitignore. Only the 12 relevant images used on the website '
    'are included in the repository.'
)

pdf.h2('C. Image Workflow - Step by Step')
pdf.bullet('Searched and selected jewellery photos from Unsplash')
pdf.bullet('Copied the image URLs into seed.js file with product data')
pdf.bullet('When user visits the site, Product API sends these URLs to frontend')
pdf.bullet('React puts the URLs in <img> tags and browser loads them from Unsplash')
pdf.bullet('Background images (slider, banner) are stored locally in public/images/')

# ─── 3. FRONTEND ───
pdf.add_page()
pdf.h1('3. Frontend - What Users See')

pdf.h2('3.1 Homepage')
pdf.para(
    'When someone opens the website, the Homepage appears first. It has 8 sections:'
)
pdf.bullet('Navbar: Fixed top menu with logo "AETERNITAS", navigation links, search, wishlist, cart icon, and login button.')
pdf.bullet('Hero Slider: 3 background images that change every 5 seconds with heading and buttons.')
pdf.bullet('Categories: 8 circular images with category names. Click to filter products.')
pdf.bullet('Featured Products: 4 special products marked "isFeatured: true" by admin.')
pdf.bullet('Best Sellers: 5 best-selling products marked "isBestSeller: true".')
pdf.bullet('Why Choose Us: 5 feature cards (certified diamonds, hallmarked gold, etc.)')
pdf.bullet('Bridal Banner: Full-width promotional banner for wedding collection.')
pdf.bullet('Testimonials: 4 customer reviews in a rotating slider.')
pdf.bullet('Instagram Section: 6 photo grid like Instagram feed.')
pdf.bullet('Footer: Links, newsletter signup, contact info.')

pdf.h2('3.2 Products Page')
pdf.para(
    'All products are displayed in a grid layout. Features:'
)
pdf.bullet('Pagination: 12 products per page')
pdf.bullet('Search: URL param ?keyword=searchterm enables search')
pdf.bullet('Category Filter: Shows only selected category products')
pdf.bullet('Sorting: Price low to high, high to low, rating, newest')
pdf.bullet('Metal Filter: Gold, Rose Gold, Platinum, Silver')
pdf.bullet('Product Card: Image, name, metal type, rating stars, price, add to cart button')

pdf.h2('3.3 Product Details Page')
pdf.para(
    'Clicking a product opens the detail page which shows:'
)
pdf.bullet('Large product image (hover to zoom)')
pdf.bullet('Thumbnail gallery if multiple images exist')
pdf.bullet('Price with discount percentage (if originalPrice exists)')
pdf.bullet('Product specifications: purity, weight, diamond carat, stock status')
pdf.bullet('Quantity selector (+/- buttons)')
pdf.bullet('Add to Cart and Buy Now buttons')
pdf.bullet('Certification badge showing the product is authenticated')

pdf.h2('3.4 Cart Page')
pdf.para(
    'The cart page shows all items the user has added:'
)
pdf.bullet('Item list with image, name, price, quantity controls (+/-), delete button')
pdf.bullet('Order summary sidebar: subtotal, GST (3%), free shipping, total')
pdf.bullet('Proceed to Checkout button')
pdf.bullet('Cart is saved in localStorage - survives page refresh')

pdf.h2('3.5 Checkout Page')
pdf.para(
    '3-step checkout wizard:'
)
pdf.bullet('Step 1 - Shipping: Address form (street, city, state, zip)')
pdf.bullet('Step 2 - Payment: Choose Razorpay (online) or Cash on Delivery')
pdf.bullet('Step 3 - Review: Order summary with items, address, payment method')
pdf.bullet('Place Order button creates the order and starts payment process')

pdf.h2('3.6 Login / Register')
pdf.para(
    'Login page: Enter email and password to sign in. "Remember me" checkbox available. '
    '"Continue with Google" button is UI only (backend not connected).'
)
pdf.para(
    'Register page: Name, email, password, confirm password. After registration, '
    'user is automatically logged in.'
)

pdf.h2('3.7 Admin Panel')
pdf.para(
    'For admin users only. Dashboard shows stats:')
pdf.bullet('Total Products count')
pdf.bullet('Total Orders count')
pdf.bullet('Total Users count')
pdf.bullet('Total Revenue (sum of all orders)')
pdf.bullet('Quick Actions: Manage Products, View Orders, Users')
pdf.para('Admin Products page has a table with add/edit/delete functionality.')

# ─── 4. BACKEND ───
pdf.add_page()
pdf.h1('4. Backend - Server Side Ka Kaam')

pdf.h2('4.1 Server Entry Point (server.js)')
pdf.para(
    'server.js is the most important file. It starts the Express server:'
)
pdf.bullet('Reads .env file variables (database URL, secret keys, etc.)')
pdf.bullet('Connects to MongoDB')
pdf.bullet('Enables CORS (allows frontend to talk to backend)')
pdf.bullet('Enables JSON body parsing')
pdf.bullet('Registers all API routes (auth, products, orders, etc.)')
pdf.bullet('Adds centralized error handler middleware')
pdf.bullet('Starts the server on port 5000')

pdf.h2('4.2 API Routes (Endpoints)')
pdf.para('Total 9 API groups hain. Har group ke alag endpoints hain:')
pdf.para('')

pdf.set_font('Helvetica', 'B', 9)
pdf.set_fill_color(245, 245, 245)
pdf.cell(35, 6, 'API Group', 1, 0, 'C', fill=True)
pdf.cell(80, 6, 'Endpoints', 1, 0, 'C', fill=True)
pdf.cell(75, 6, 'Purpose', 1, 1, 'C', fill=True)

api_data = [
    ['Auth', 'POST /register, POST /login, GET /profile, PUT /profile', 'User registration, login, profile'],
    ['Categories', 'GET /', 'Sabhi categories fetch karna'],
    ['Products', 'GET /, GET /:id, GET /featured, GET /bestsellers, POST /, PUT /:id, DELETE /:id', 'Product CRUD aur filtering'],
    ['Orders', 'POST /, GET /, GET /myorders, GET /:id, PUT /:id/pay, PUT /:id/deliver, POST /razorpay', 'Order management aur payment'],
    ['Cart', 'GET /, POST /, PUT /:id, DELETE /:id', 'Cart operations per user'],
    ['Wishlist', 'GET /, POST /', 'Wishlist add/remove'],
    ['Reviews', 'GET /:id, POST /:id', 'Product reviews'],
    ['Coupons', 'GET /, POST /validate, POST /', 'Coupon management'],
    ['Config', 'GET /razorpay', 'Razorpay public key dena'],
]

for row in api_data:
    pdf.set_font('Helvetica', '', 8)
    pdf.cell(35, 5, row[0], 1, 0, 'C')
    pdf.cell(80, 5, row[1], 1, 0)
    pdf.cell(75, 5, row[2], 1, 1)

pdf.ln(5)

pdf.h2('4.3 Database (MongoDB Collections)')
pdf.para('8 collections bani hain MongoDB mein:')
pdf.bullet('users: Name, email, password, isAdmin, address, etc.')
pdf.bullet('categories: Name, slug, image')
pdf.bullet('products: Name, price, images, category (linked), metal, weight, rating, stock, etc.')
pdf.bullet('orders: User (linked), orderItems, shippingAddress, paymentStatus, deliveryStatus')
pdf.bullet('carts: User (linked), items array with product, qty, price')
pdf.bullet('wishlists: User (linked), products array')
pdf.bullet('reviews: User + Product (linked), rating, comment')
pdf.bullet('coupons: Code, discount, expiry date, active status')

pdf.h2('4.4 Authentication (JWT Token)')
pdf.para(
    'Jab user login karta hai to server ek JWT (JSON Web Token) generate karta hai. '
    'Yeh token user ki ID ko encrypt karta hai aur 30 din tak valid rehta hai.'
)
pdf.para(
    'Token frontend par localStorage mein save ho jata hai. Har baar jab frontend API call karta hai '
    'to yeh token "Authorization: Bearer <token>" header mein bhejta hai. Backend token verify karta '
    'hai aur user identify karta hai.'
)
pdf.bullet('Protect Middleware: Check karta hai ki valid token hai ya nahi. Agar nahi to 401 error.')
pdf.bullet('Admin Middleware: Check karta hai ki user admin hai ya nahi. Agar nahi to 401 error.')

# ─── 5. PAYMENT ───
pdf.add_page()
pdf.h1('5. Payment - Razorpay Integration')

pdf.para(
    'Razorpay ek Indian payment gateway hai. Humne iski test mode keys use ki hain, '
    'jisse bina real payment ke order place kar sakte hain.'
)

pdf.h2('Payment Flow (Step by Step)')
pdf.para(
    'Step 1: User checkout par "Place Order" button dabata hai.'
)
pdf.para(
    'Step 2: Frontend first POST /api/orders call karta hai jo order database mein create karta hai.'
)
pdf.para(
    'Step 3: Agar payment method Razorpay hai to frontend POST /api/orders/razorpay call karta hai '
    'jisme amount bhejta hai. Backend Razorpay ke server par ek order create karta hai aur order_id return karta hai.'
)
pdf.para(
    'Step 4: Frontend Razorpay ka payment dialog kholta hai using order_id aur public key.'
)
pdf.para(
    'Step 5: User payment karta hai (test mode mein card number 4111 1111 1111 1111 use kar sakte hain).'
)
pdf.para(
    'Step 6: Payment successful hone par cart clear ho jata hai aur user home page par redirect ho jata hai.'
)
pdf.para(
    'COD (Cash on Delivery): Payment dialog nahi khulta. Seedha order create hota hai aur user ko confirmation dikhta hai.'
)

pdf.h2('Important Keys')
pdf.bullet('RAZORPAY_KEY_ID: rzp_test_T1A2UucWLuE7fo (public key, frontend ko bheji jati hai)')
pdf.bullet('RAZORPAY_KEY_SECRET: Secret key, sirf backend pe rehti hai')
pdf.bullet('Amount: Backend amount ko 100 se multiply karta hai (kyunki Razorpay paise mein amount leta hai)')

# ─── 6. DEPLOYMENT ───
pdf.add_page()
pdf.h1('6. Deployment - Website Online Kaise Hui')

pdf.h2('6.1 GitHub Par Code Push')
pdf.para(
    'Sabse pehle humne project ka Git repository banaya. Phir saari files ko stage kiya '
    'aur commit kiya. Uske baad GitHub par repo banaya aur code push kiya.'
)
pdf.code_block('git init\ngit add .\ngit commit -m "Initial commit"\ngit remote add origin https://github.com/praveen5925/aeternitas.git\ngit push -u origin master')

pdf.h2('6.2 Render.com Par Deploy')
pdf.para(
    'Render ek cloud platform hai jahan free mein website host kar sakte hain. '
    'Yahan humne ek Web Service banaya aur GitHub repo connect kiya.'
)
pdf.para('Build Command (Render par set kiya):')
pdf.code_block('cd frontend && npm install --include=dev && npm run build && cd ../backend && npm install')

pdf.para('Start Command:')
pdf.code_block('cd backend && node server.js')

pdf.h2('6.3 Environment Variables (Render Dashboard)')
pdf.para(
    'Render ke dashboard par jaakar Environment tab mein yeh variables set kiye:'
)
pdf.bullet('MONGO_URI: MongoDB Atlas ka connection string')
pdf.bullet('JWT_SECRET: Token sign karne ke liye secret key')
pdf.bullet('NODE_ENV = production: Production mode ON')
pdf.bullet('RAZORPAY_KEY_ID aur RAZORPAY_KEY_SECRET: Payment keys')
pdf.bullet('SEED_DB = true: Pehli baar database seed karne ke liye (baad mein hata diya)')

pdf.h2('6.4 MongoDB Atlas (Cloud Database)')
pdf.para(
    'MongoDB Atlas par free cluster banaya. Wahan se connection string li aur Render par set kiya. '
    'Network Access mein 0.0.0.0/0 add kiya (kisi bhi IP se connection allow) aur Database Access '
    'mein ek user banaya (username: aeternitas).'
)

# ─── 7. ALL FUNCTIONALITIES ───
pdf.add_page()
pdf.h1('7. All Features - Ek Nazar Mein')

pdf.h2('User Features')
pdf.bullet('Browse Products: Sabhi products grid mein dekhna')
pdf.bullet('Search: Name se product search karna')
pdf.bullet('Filter: Category, metal, price range se filter karna')
pdf.bullet('Sort: Price, rating ke hisaab se sort karna')
pdf.bullet('Product Details: Image zoom, details, price dekhna')
pdf.bullet('Add to Cart: Cart mein product daalna')
pdf.bullet('Update Cart: Quantity badhana/ghatana, item remove karna')
pdf.bullet('Wishlist: Favorite products save karna')
pdf.bullet('Register/Login: Account banana aur login karna')
pdf.bullet('Checkout: Address daalna, payment karna, order place karna')
pdf.bullet('Razorpay Payment: Online payment karna')
pdf.bullet('Cash on Delivery: Payment delivery pe karna')

pdf.h2('Admin Features')
pdf.bullet('Dashboard: Products, orders, users, revenue ka statistics')
pdf.bullet('Add Product: Naya product daalna (name, price, description, category)')
pdf.bullet('Edit Product: Existing product ki info badalna')
pdf.bullet('Delete Product: Product hatana')
pdf.bullet('View Orders: Saare orders ki list')
pdf.bullet('Mark Delivered: Order delivered mark karna')

pdf.h2('Technical Features')
pdf.bullet('Redux State Management: Auth aur cart ka state globally manage hota hai')
pdf.bullet('JWT Authentication: Secure login system')
pdf.bullet('REST API: Backend se JSON data aata hai')
pdf.bullet('Responsive Design: Mobile, tablet, desktop sab par sahi dikhta hai')
pdf.bullet('Animations: Framer Motion se smooth transitions')
pdf.bullet('Tailwind CSS: Custom theme with gold/maroon/cream colors')
pdf.bullet('Error Handling: Backend par centralized error handler')
pdf.bullet('Async Handler: Express-async-handler se crash prevention')

# ─── 8. KNOWN ISSUES ───
pdf.add_page()
pdf.h1('8. Known Issues (jo fix nahi hue)')
pdf.bullet('Password Mismatch: Register page par agar do passwords match nahi karte to koi error message nahi dikhta - silently fail ho jata hai')
pdf.bullet('Cart Persistence: Logout karne par cart clear nahi hota. Agar doosra user login kare to usse pichle user ka cart dikhta hai')
pdf.bullet('Loading States: Kuch pages par loading spinner nahi hai (admin pages)')
pdf.bullet('No Email Verification: Register karte time email verify nahi hota')
pdf.bullet('Image Upload: Admin ko image URL manually daalni padti hai, upload button nahi hai')
pdf.bullet('No Tests: Automated tests nahi likhe gaye (Jest, React Testing Library)')

# ─── 9. HOW TO RUN LOCALLY ───
pdf.add_page()
pdf.h1('9. Local Machine Mein Kaise Chalayein')
pdf.para('Agar koi apne computer par ye project chalana chahe to ye steps hain:')

pdf.h2('Requirements')
pdf.bullet('Node.js (v18+)')
pdf.bullet('MongoDB (local ya Atlas)')

pdf.h2('Steps')
pdf.para('1. GitHub se code clone karein:')
pdf.code_block('git clone https://github.com/praveen5925/aeternitas.git\ncd aeternitas')

pdf.para('2. Dependencies install karein:')
pdf.code_block('cd backend && npm install\ncd ../frontend && npm install\ncd ..')

pdf.para('3. backend/.env file banayein aur yeh daalein:')
pdf.code_block('MONGO_URI=mongodb://localhost:27017/aeternitas\nJWT_SECRET=your_secret_key\nJWT_EXPIRE=30d\nPORT=5000\nRAZORPAY_KEY_ID=rzp_test_your_key\nRAZORPAY_KEY_SECRET=your_secret')

pdf.para('4. Database seed karein (ek baar):')
pdf.code_block('cd backend && node seed.js')

pdf.para('5. Server aur frontend start karein:')
pdf.code_block('# Terminal 1 - Backend\ncd backend && npm run dev\n\n# Terminal 2 - Frontend\ncd frontend && npm run dev')

pdf.para('6. Browser mein http://localhost:3000 kholen')

# ─── SAVE ───
output = r'C:\.vscode\1\AETERNITAS_Project_Explanation.pdf'
pdf.output(output)
print(f'PDF saved to: {output}')
print(f'Total pages: {pdf.page_no()}')
