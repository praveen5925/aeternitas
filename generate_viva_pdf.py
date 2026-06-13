from fpdf import FPDF

class VivaPDF(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font('Helvetica', 'I', 8)
            self.set_text_color(130)
            self.cell(0, 8, 'AETERNITAS - Viva Voce Questions & Answers', 0, 0, 'C')
            self.ln(12)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(130)
        self.cell(0, 10, f'Page {self.page_no()}/{{nb}}', 0, 0, 'C')

    def section_title(self, title):
        self.set_font('Helvetica', 'B', 14)
        self.set_text_color(128, 0, 32)
        self.cell(0, 10, title, 0, 1, 'L')
        self.set_draw_color(212, 175, 55)
        self.set_line_width(0.5)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(4)

    def qa(self, num, question, answer):
        self.set_font('Helvetica', 'B', 10)
        self.set_text_color(26, 26, 46)
        self.cell(0, 7, f'Q{num}. {question}', 0, 1, 'L')
        self.set_font('Helvetica', '', 9)
        self.set_text_color(60, 60, 60)
        self.multi_cell(0, 5, answer)
        self.ln(3)


pdf = VivaPDF()
pdf.alias_nb_pages()
pdf.set_auto_page_break(auto=True, margin=20)
pdf.add_page()

pdf.set_font('Helvetica', 'B', 22)
pdf.set_text_color(128, 0, 32)
pdf.cell(0, 12, 'AETERNITAS', 0, 1, 'C')
pdf.set_font('Helvetica', '', 12)
pdf.set_text_color(100, 100, 100)
pdf.cell(0, 7, 'Luxury Jewellery E-Commerce Platform', 0, 1, 'C')
pdf.ln(2)
pdf.set_font('Helvetica', 'B', 16)
pdf.set_text_color(26, 26, 46)
pdf.cell(0, 10, 'Viva Voce - 80 Questions & Answers', 0, 1, 'C')
pdf.set_draw_color(212, 175, 55)
pdf.set_line_width(1)
pdf.line(60, pdf.get_y(), 150, pdf.get_y())
pdf.ln(8)

# ─── 1. FRONTEND (REACT) ───
pdf.section_title('1. Frontend (React) - 10 Questions')

pdf.qa(1, 'What is the role of React Router in this project?',
    'React Router (react-router-dom v6) enables client-side navigation between pages like Home, Products, Cart, and Admin without full page reloads. Routes are defined in App.jsx using <Routes> and <Route> components with paths mapped to page components such as <Home />, <Products />, and <Checkout />.')

pdf.qa(2, 'How is global state managed in the frontend?',
    'Global state is managed using Redux Toolkit (@reduxjs/toolkit). Two slices are defined: authSlice (user authentication state) and cartSlice (shopping cart items). The store is configured in store/index.js and provided to the React component tree via <Provider store={store}> in main.jsx.')

pdf.qa(3, 'Explain the use of Redux createAsyncThunk in authSlice.',
    'createAsyncThunk handles asynchronous API calls for login, registration, and profile update. It dispatches pending, fulfilled, and rejected actions automatically. For example, the login thunk posts credentials to /api/auth/login, stores the returned user data (including JWT) in localStorage, and returns the payload to update the Redux store.')

pdf.qa(4, 'How does the cart persist across page reloads?',
    'Cart state is initialized from localStorage in cartSlice.js. Every mutation (addToCart, removeFromCart, updateQty, clearCart) writes the updated state back to localStorage using JSON.stringify(). This ensures cart contents survive page refreshes.')

pdf.qa(5, 'What is the purpose of the api.js utility file?',
    'api.js creates a preconfigured Axios instance with baseURL set to "/api". It attaches an Authorization header with the Bearer JWT token from localStorage on every request via an interceptor, ensuring authenticated API calls without repeating token logic in each component.')

pdf.qa(6, 'How is the navbar implemented and what features does it provide?',
    'Navbar.jsx is a fixed top navigation with: logo (AETERNITAS), desktop menu links (Home, Collections, Necklaces, etc.), a search bar with animated expand/collapse, dark mode toggle (adds "dark" class to html element), wishlist and cart icon links with item count badge, and a user dropdown (profile, admin link, logout) shown conditionally based on auth state.')

pdf.qa(7, 'Explain the checkout flow implemented in Checkout.jsx.',
    'Checkout.jsx implements a 3-step wizard using state (step 1/2/3): (1) Shipping Address form, (2) Payment Method selection (Razorpay or COD), (3) Order Review with item summary and totals. On "Place Order", it calls POST /api/orders to create the order, then if Razorpay is selected, creates a Razorpay payment order and opens the Razorpay checkout dialog.')

pdf.qa(8, 'How is the product listing page filtered and sorted?',
    'Products.jsx uses URL searchParams for keyword and category filtering via useSearchParams(). It also maintains local filters state for metal type, price range, and sort order. API calls include these as query parameters. The backend controller (productController.js) processes these into MongoDB query filters with $regex for keyword and pagination using limit/skip.')

pdf.qa(9, 'What animations and UI libraries are used?',
    'Framer Motion is used for page transitions (fade-in on route change), animated presence (navbar menu, search bar, checkout steps), and scroll-triggered animations (whileInView). React Icons (HiOutline set) provides iconography. Tailwind CSS handles all styling with a custom theme (gold, maroon, cream, luxury colors).')

pdf.qa(10, 'How is the admin panel structured?',
    'The admin panel has three routes: /admin (dashboard with stats cards for products, orders, users, revenue), /admin/products (CRUD table with inline add/edit/delete forms), and /admin/orders (order list with delivery marking). All admin routes are protected by the admin middleware on the backend and conditionally rendered on the frontend based on user.isAdmin.')

# ─── 2. BACKEND (NODE.JS / EXPRESS) ───
pdf.section_title('2. Backend (Node.js / Express) - 10 Questions')

pdf.qa(11, 'What is the entry point of the backend server and how is it structured?',
    'server.js is the entry point. It loads env vars via dotenv, connects to MongoDB via connectDB(), creates an Express app, applies middleware (cors, json parser, urlencoded), mounts route handlers under /api/* paths, and starts listening on PORT 5000. The error handler middleware is applied last to catch all errors.')

pdf.qa(12, 'Explain the MVC architecture used in the backend.',
    'The backend follows MVC: Models (Mongoose schemas in /models - User, Product, Order, Cart, etc.), Views (not applicable as this is a JSON API), and Controllers (business logic in /controllers - authController, productController, etc.). Routes in /routes map HTTP methods and paths to controller functions, with middleware for auth and error handling.')

pdf.qa(13, 'How is error handling implemented?',
    'A centralized error handler in middleware/error.js catches all errors passed via next(err). It sets the status code (defaults to 500 if res.statusCode is 200) and returns JSON with message and stack trace (hidden in production). Additionally, express-async-handler wraps async route handlers to catch promise rejections.')

pdf.qa(14, 'What is the purpose of the seed.js file?',
    'seed.js populates the database with initial data: admin user (Praveen), test user (Priya Sharma), 8 categories, and 10 sample products with realistic jewellery data (prices, metal types, images from Unsplash). It uses deleteMany() to clear existing data before inserting, making it safe to re-run.')

pdf.qa(15, 'How does the backend handle file uploads for product images?',
    'Currently, the backend expects image URLs as strings (stored in the images array of the Product model). Cloudinary and multer are listed as dependencies but not fully integrated. The admin form accepts a text input for image URL. Production implementation would use multer for multipart upload and Cloudinary SDK for cloud storage.')

pdf.qa(16, 'Explain the use of environment variables in the backend.',
    'Environment variables in .env configure: MONGO_URI (MongoDB connection string), JWT_SECRET and JWT_EXPIRE (token signing), PORT, CLOUDINARY credentials, RAZORPAY keys, and EMAIL_USER/PASS for Nodemailer. dotenv.config() in server.js loads these into process.env.')

pdf.qa(17, 'How are relationships between collections managed in Mongoose?',
    'Relationships use ObjectId references with ref and populate(). For example, Cart.items[].product references the Product model, Order.user references User, and Review.product references Product. The populate() method retrieves full related documents when querying.')

pdf.qa(18, 'What middleware is applied globally in the backend?',
    'Global middleware includes: cors() (cross-origin requests), express.json() (JSON body parsing), express.urlencoded({extended: true}) (form data parsing), and errorHandler (centralized error responses). Route-level middleware includes protect (JWT verification) and admin (admin role check).')

pdf.qa(19, 'How does the backend handle payment processing with Razorpay?',
    'The createRazorpayOrder controller instantiates the Razorpay SDK with key_id and key_secret from env vars. It creates an order with amount (in paise), currency (INR), and a receipt ID. The order ID is returned to the frontend, which initializes the Razorpay checkout with that order_id.')

pdf.qa(20, 'What is the role of the users route file?',
    'routes/users.js handles admin-only user management: GET /api/users lists all users (with admin middleware), GET /api/users/:id retrieves a single user by ID, and DELETE /api/users/:id removes a user. All use the same controller functions from authController.')

# ─── 3. DATABASE (MONGODB / MONGOOSE) ───
pdf.section_title('3. Database (MongoDB / Mongoose) - 8 Questions')

pdf.qa(21, 'What MongoDB collections does the project use?',
    'Eight collections: users, products, categories, orders, carts, wishlists, reviews, and coupons. Each has a corresponding Mongoose model file in /backend/models.')

pdf.qa(22, 'Explain the User schema and its features.',
    'The User schema includes: name, email (unique), password (hashed via bcrypt pre-save hook), avatar, isAdmin (boolean), isVerified, phone, and an embedded address subdocument. The matchPassword instance method compares plaintext passwords with the stored hash using bcrypt.compare().')

pdf.qa(23, 'How is the Product schema designed for a jewellery store?',
    'Product includes: name, slug (auto-generated from name for SEO-friendly URLs), category (ObjectId ref), images array, description, price, originalPrice (for discount display), metal (enum: Gold/Rose Gold/White Gold/Platinum/Silver), purity (e.g., 18K, 22K), weight, diamondCarat, rating, numReviews, stock, isFeatured, and isBestSeller booleans.')

pdf.qa(24, 'What is the purpose of the slug field in Product and Category schemas?',
    'The slug is a URL-friendly version of the name (lowercase, hyphens instead of spaces, special chars removed). It is auto-generated in a pre-save hook. It enables SEO-friendly URLs and is marked as unique to prevent duplicate entries.')

pdf.qa(25, 'How is the Order schema structured for tracking purchases?',
    'Order contains: user (ObjectId ref), orderItems array (embedded: name, qty, image, price, product ref), shippingAddress (embedded: street, city, state, zip, country), paymentMethod, paymentResult (id, status, etc.), pricing fields (itemsPrice, taxPrice, shippingPrice, totalPrice), and status booleans (isPaid, paidAt, isDelivered, deliveredAt, status string).')

pdf.qa(26, 'Explain the Cart and Wishlist schemas.',
    'Cart has a user reference and an items array with embedded product details (product ref, name, image, price, qty). Wishlist has a user reference and a products array of ObjectId refs to Product. Both are user-specific and created on first interaction.')

pdf.qa(27, 'How is the Review schema linked to products and users?',
    'Review references both user and product via ObjectId. It stores rating (1-5), comment, and denormalized name/avatar from the user. After creating a review, the controller recalculates the product\'s average rating and review count, updating the Product document.')

pdf.qa(28, 'How does the Coupon schema support discount logic?',
    'Coupon has: code (unique, auto-uppercased), discount (number), type (percentage or fixed), minAmount (minimum order value), expiresAt (expiry date), and isActive boolean. The validateCoupon controller checks existence, active status, and expiry before returning the coupon for discount calculation.')

# ─── 4. AUTHENTICATION (JWT) ───
pdf.section_title('4. Authentication (JWT) - 8 Questions')

pdf.qa(29, 'How is JWT authentication implemented in this project?',
    'JWT tokens are generated using jsonwebtoken library. The generateToken utility creates a token with { id: user._id } payload, signed with JWT_SECRET from env, and expiration set by JWT_EXPIRE (30d). On login/register, the token is returned to the client, stored in localStorage, and sent in Authorization header as Bearer <token>.')

pdf.qa(30, 'Explain the protect middleware in detail.',
    'The protect middleware extracts the token from the Authorization header (after "Bearer "), verifies it using jwt.verify() with JWT_SECRET, fetches the user from DB by decoded.id (excluding password), and attaches the user object to req.user. If token is missing or invalid, it returns 401 immediately with proper return statement.')

pdf.qa(31, 'How does the admin middleware restrict access?',
    'The admin middleware checks if req.user.isAdmin is true (set during protect middleware). If not, it returns 401 "Not authorized as admin". This protects routes like product creation, order management, and user management from unauthorized non-admin users.')

pdf.qa(32, 'How is password security handled in the User model?',
    'Passwords are hashed using bcryptjs with salt rounds of 10 in a pre-save hook (only if password is modified). The matchPassword method compares entered passwords with the stored hash using bcrypt.compare(). The password field is excluded from queries using .select(\'-password\') on user fetch operations.')

pdf.qa(33, 'What happens if the JWT token expires?',
    'If a token expires, jwt.verify() throws an error, which is caught in the protect middleware, and the response returns 401 "Not authorized". The frontend can then redirect the user to the login page. The JWT_EXPIRE env variable is set to 30 days.')

pdf.qa(34, 'How does the frontend manage authentication state?',
    'The frontend stores the user object (including token) in localStorage after login/register. On app load, authSlice initializes from localStorage. The api.js interceptor reads the token from localStorage and attaches it to all requests. The logout action removes the user from localStorage and resets Redux state.')

pdf.qa(35, 'How is the registration flow protected from duplicate emails?',
    'The registerUser controller checks if a user with the given email already exists using User.findOne({email}). If found, it returns 400 "User already exists". The email field in the User schema also has a unique index for database-level uniqueness enforcement.')

pdf.qa(36, 'What happens if a user profile is updated?',
    'The updateUserProfile controller fetches the authenticated user by req.user._id, updates name, email, phone, address, and optionally the password. After saving, it generates a new token and returns updated user data. The pre-save hook rehashes the password only if modified.')

# ─── 5. RAZORPAY PAYMENT ───
pdf.section_title('5. Razorpay Payment Integration - 8 Questions')

pdf.qa(37, 'How is Razorpay integrated into the checkout flow?',
    'Razorpay node SDK is used server-side to create orders. The frontend sends amount to POST /api/orders/razorpay, which returns an order_id. The frontend then initializes the Razorpay checkout with options (key, amount, currency, name, description, order_id) and opens it via new window.Razorpay(options).')

pdf.qa(38, 'What happens when a Razorpay payment is successful?',
    'In the handler callback of the Razorpay options, the cart is cleared (dispatch clearCart()) and the user is redirected to the home page. The payment result (id, status, order_id) should be sent to the backend to update the order payment status via updateOrderToPaid.')

pdf.qa(39, 'How is the Razorpay API key exposed to the frontend?',
    'A dedicated endpoint GET /api/config/razorpay sends only the RAZORPAY_KEY_ID (public key) as a plain string response. This is called during checkout to obtain the key for initializing the Razorpay checkout. The secret key remains server-side only.')

pdf.qa(40, 'What happens if the Razorpay payment is cancelled?',
    'If the payment is cancelled (the modal is closed), the handler callback is not called. The order is not created in the database, no charge occurs, and the user remains on the checkout page to retry or choose a different payment method.')

pdf.qa(41, 'How are payment amounts formatted for Razorpay?',
    'Razorpay expects amounts in paise (1 Rupee = 100 paise). The createRazorpayOrder controller multiplies the amount by 100 before creating the order. The frontend sends the amount in Rupees from the cart total calculation.')

pdf.qa(42, 'What fields are stored in the order payment result?',
    'The payment result stored in the Order schema includes: id (Razorpay payment ID), status (e.g., captured), update_time, and email_address. These are saved via the updateOrderToPaid controller when payment confirmation is received.')

pdf.qa(43, 'How does Cash on Delivery (COD) differ from Razorpay in the flow?',
    'For COD, the order is created directly via POST /api/orders without Razorpay order creation. The order is marked as not paid. Payment happens at delivery. The frontend skips the Razorpay checkout initialization and redirects to confirmation immediately after order creation.')

pdf.qa(44, 'What validation exists for Razorpay orders on the backend?',
    'The createRazorpayOrder controller receives the amount from the request body and passes it to razorpay.orders.create(). Razorpay validates the amount and returns an order object. The backend currently does not cross-verify the amount against the database cart total before creating the payment order.')

# ─── 6. API DESIGN & REST ───
pdf.section_title('6. API Design & REST - 8 Questions')

pdf.qa(45, 'What are the main API endpoint groups?',
    'Nine endpoint groups under /api: auth (register, login, profile), categories, products (CRUD, featured, bestsellers), orders (CRUD, payment, delivery), cart (CRUD), wishlist, reviews, coupons, and config/razorpay. Each group follows RESTful conventions with appropriate HTTP methods.')

pdf.qa(46, 'How is pagination implemented in the products API?',
    'The getProducts controller accepts query params pageNumber (default 1) and pageSize (fixed at 12). It uses Product.countDocuments() for total count and Product.find().limit(pageSize).skip(pageSize * (page-1)) for paginated results. The response includes page, pages (total pages), and count.')

pdf.qa(47, 'How does the search/filter API work for products?',
    'The keyword query param triggers a MongoDB $regex search on the product name field (case-insensitive). The category query param first looks up the Category collection to find matching category ObjectId, then filters by that ID. Both can be combined for filtered search results.')

pdf.qa(48, 'What HTTP status codes are used consistently?',
    '200 (success), 201 (created - for new resources), 400 (bad request / validation error), 401 (unauthorized - missing/invalid token), 404 (not found - resource by ID), and 500 (server error via error middleware). The errorHandler middleware defaults unknown errors to 500.')

pdf.qa(49, 'How are related resources populated in API responses?',
    'Mongoose\'s .populate() method is used extensively. Products populate the category field with name and slug. Orders populate user with name and email. Carts populate items.product with full product details. Wishlists populate products array with full product documents.')

pdf.qa(50, 'What is the API contract for creating a product?',
    'POST /api/products requires admin authentication. The request body is passed directly to new Product(req.body), which validates against the Product schema. Required fields: name, category (ObjectId), description, price. Returns 201 with created product JSON.')

pdf.qa(51, 'How does the wishlist toggle API work?',
    'POST /api/wishlist with body {productId} toggles the product: if already in wishlist, it removes it; otherwise adds it. The backend checks existence via wishlist.products.find(p => p.toString() === productId) and either filters it out or pushes it. The same endpoint handles both add and remove.')

pdf.qa(52, 'How are coupon validation requests handled?',
    'POST /api/coupons/validate with body {code} looks up the Coupon collection by uppercase code and isActive: true. It also checks the expiresAt date against current time. Returns the coupon if valid, or 404/400 errors with descriptive messages.')

# ─── 7. TESTING & DEBUGGING ───
pdf.section_title('7. Testing & Debugging - 8 Questions')

pdf.qa(53, 'What testing approach was used for this project?',
    'Manual testing was primarily used, covering all user flows (registration, login, product browsing, cart, checkout, admin operations). API endpoints were tested with Postman and browser dev tools. No automated test suite (Jest, React Testing Library) was implemented in the current version.')

pdf.qa(54, 'What debugging tools were used during development?',
    'Backend: console.log() for request tracing, Postman for API testing, MongoDB Compass for database inspection, nodemon for auto-restart. Frontend: React Developer Tools (component state inspection), Redux DevTools (action/state tracing), browser Network tab (API request inspection), Vite HMR for instant feedback.')

pdf.qa(55, 'How were API endpoints tested?',
    'Each endpoint was tested with Postman using appropriate HTTP methods, request bodies, headers (Authorization Bearer token), and query parameters. Both success scenarios and error scenarios (invalid data, missing auth, non-existent IDs) were verified for correct status codes and error messages.')

pdf.qa(56, 'What are the known issues with the registration form?',
    'Two issues: (1) Password mismatch validation is silent - the Register.jsx exits with return without showing an error message. (2) The catch block in authSlice returns generic "Registration failed" regardless of actual error cause. Fixes: add error state variable for display, pass actual error message from payload.')

pdf.qa(57, 'What cart-related bugs exist in the current version?',
    'Cart data in localStorage is not cleared on logout. If a different user logs in on the same device, they see the previous user\'s cart items. The fix is to dispatch clearCart() in the logout thunk. Also, there is no server-side cart sync - cart is purely client-side.')

pdf.qa(58, 'What security testing considerations are recommended?',
    'Add rate limiting (express-rate-limit) on auth endpoints to prevent brute-force. Perform npm audit for dependency vulnerabilities. Add XSS/CSRF protection. Use Helmet middleware for security headers. Never commit real secrets to version control (use .env.example instead).')

pdf.qa(59, 'How was the Razorpay payment flow tested?',
    'Razorpay provides a test mode with predefined test card numbers (4111 1111 1111 1111, any future expiry, CVV 123). The test mode is enabled by using test API keys from the Razorpay dashboard. Successful and cancelled payment scenarios were verified.')

pdf.qa(60, 'What recommendations exist for production-level testing?',
    'Implement automated testing with Jest and React Testing Library (unit/integration), Cypress for end-to-end testing, GitHub Actions for CI/CD, Supertest for API regression testing, and JMeter/k6 for load testing. Target minimum 80% code coverage across all modules.')

# ─── 8. PROJECT ARCHITECTURE ───
pdf.section_title('8. Project Architecture & Workflow - 8 Questions')

pdf.qa(61, 'Describe the overall project structure.',
    'Root has package.json with concurrently for running both client and server. /backend holds the Express API (MVC: models, controllers, routes, middleware, config, utils) and seed.js for DB seeding. /frontend holds the Vite + React app (pages, components, store, utils). Configuration files (tailwind, postcss, eslint, vite) are at the frontend root.')

pdf.qa(62, 'How does the development workflow work?',
    'npm run dev at root runs concurrently: "cd backend && npm start" (Express on port 5000) and "cd frontend && npm run dev" (Vite on port 3000). Vite proxies /api requests to the backend via vite.config.js proxy setting. The backend can also be run separately with nodemon via "cd backend && npm run dev".')

pdf.qa(63, 'What is the purpose of the concurrently package?',
    'concurrently allows running multiple npm scripts in parallel from a single command. In this project, it starts both the backend (Express API) and frontend (Vite dev server) simultaneously, with output prefixed by [server] and [client] labels for easy debugging.')

pdf.qa(64, 'How is the frontend proxy configured for API calls?',
    'In vite.config.js, the server.proxy setting maps /api requests to http://localhost:5000 (the backend port). This avoids CORS issues during development and allows the frontend to make relative API calls (e.g., axios.get(\'/api/products\') instead of full URLs).')

pdf.qa(65, 'Explain the Tailwind CSS configuration and custom theme.',
    'tailwind.config.js defines custom colors (cream: #FFF8F0, gold: #D4AF37, maroon: #800020, luxury: #1A1A2E) and fonts (Playfair Display for serif headings, Poppins for sans-serif body). Content paths scan index.html and all src/**/*.{js,jsx,ts,tsx} for class usage. No darkMode configuration is set despite the Navbar toggle.')

pdf.qa(66, 'What is the purpose of the .gitignore file?',
    'The .gitignore in the frontend directory (and ideally in the root) excludes node_modules/, .env files with secrets, dist/ (build output), and other generated files from version control. This prevents committing dependencies, secrets, and build artifacts to the repository.')

pdf.qa(67, 'How are the documentation files generated?',
    'Python scripts in the project root (generate_doc.py, generate_arch_diagram.py, generate_er.py, generate_testing_doc.py, generate_viva_pdf.py) use the python-docx library to generate formatted Word documents. These scripts programmatically create structured content with tables, headings, and formatted text.')

pdf.qa(68, 'What is the purpose of the eslint configuration?',
    'eslint.config.js (flat config format for ESLint v9+) sets up React-specific linting rules via eslint-plugin-react-hooks and eslint-plugin-react-refresh. It extends @eslint/js recommended config and applies browser/ES2020 globals. Run with "cd frontend && npm run lint".')

# ─── 9. SECURITY & DEPLOYMENT ───
pdf.section_title('9. Security & Deployment - 6 Questions')

pdf.qa(69, 'How are sensitive credentials protected in this project?',
    'Credentials (MongoDB URI, JWT secret, Cloudinary keys, Razorpay keys, email password) are stored in .env files which are excluded from version control. The .env.example template should be committed instead. However, the current .env file contains placeholder values and one real email password, which is a security concern.')

pdf.qa(70, 'What is the recommended production deployment strategy?',
    'Build the frontend with "cd frontend && npm run build" (outputs to dist/). Serve the static files from the Express backend by adding express.static middleware. Set NODE_ENV=production. Use a process manager like PM2 for the Node server. Deploy on platforms like Vercel, Netlify, or AWS EC2.')

pdf.qa(71, 'How would you add rate limiting to the authentication endpoints?',
    'Install express-rate-limit, create a limiter middleware (e.g., 5 requests per minute per IP), and apply it to the login and register routes. This prevents brute-force attacks and credential stuffing. Example: rateLimit({windowMs: 60*1000, max: 5, message: "Too many attempts"})')

pdf.qa(72, 'What CSRF protection measures are in place?',
    'Currently, no CSRF protection is implemented. Since the API uses JWT tokens stored in localStorage and sent via Authorization header (not cookies), it is less vulnerable to CSRF. However, for production, additional measures like SameSite cookies or CSRF tokens should be considered.')

pdf.qa(73, 'How can the application be secured against XSS attacks?',
    'React automatically escapes JSX expressions, preventing XSS in rendered content. However, avoid using dangerouslySetInnerHTML. Sanitize user inputs on both client and server sides. Use Helmet middleware for setting secure HTTP headers (Content-Security-Policy, X-Content-Type-Options, etc.)')

pdf.qa(74, 'What environment-specific configuration is needed for deployment?',
    'Production .env needs: production MONGO_URI (Atlas cluster), real RAZORPAY live keys, production CLOUDINARY credentials, strong JWT_SECRET, NODE_ENV=production, and real SMTP credentials for Nodemailer. The frontend needs VITE_API_URL pointing to the production backend domain.')

# ─── 10. GENERAL FULL STACK ───
pdf.section_title('10. General Full Stack - 6 Questions')

pdf.qa(75, 'What are the main dependencies of the backend?',
    'Production: express (web framework), mongoose (MongoDB ODM), bcryptjs (password hashing), jsonwebtoken (JWT auth), cors, dotenv, multer (file upload), razorpay (payment), cloudinary (image storage), nodemailer (email), express-async-handler (error handling). Dev: nodemon (auto-restart).')

pdf.qa(76, 'What are the main dependencies of the frontend?',
    'Production: react, react-dom, react-router-dom (routing), @reduxjs/toolkit + react-redux (state), axios (HTTP), framer-motion (animations), react-icons, swiper (carousel), tailwindcss + postcss + autoprefixer (styling). Dev: vite (bundler), @vitejs/plugin-react, eslint + plugins, @types/react.')

pdf.qa(77, 'How does the application handle loading states?',
    'On the frontend, pages use local loading states. Products.jsx shows animated pulse skeleton cards while fetching. ProductDetails.jsx shows a spinning loader. Auth forms show a spinner on the submit button during API calls (via Redux loading state). Admin pages show no explicit loading state.')

pdf.qa(78, 'What responsive design techniques are used?',
    'Tailwind responsive breakpoints (sm:, md:, lg:) are used throughout. The grid system adapts: 2 columns on mobile, 3-4 on tablet, 4-5 on desktop for product grids. Navbar hides desktop menu on mobile (lg:hidden). Cart and checkout use single-column on mobile, multi-column on larger screens.')

pdf.qa(79, 'How is the application tested end-to-end?',
    'Currently, end-to-end testing is manual: user registration, product browsing, adding items to cart, proceeding through checkout steps, completing Razorpay test payment, and verifying admin operations. Automated E2E testing with Cypress is recommended as a production improvement.')

pdf.qa(80, 'What improvements would you prioritize for production readiness?',
    '1. Add automated tests (Jest + Cypress). 2. Implement CI/CD pipeline. 3. Fix known bugs (password validation, cart persistence on logout). 4. Add file upload for product images via Cloudinary. 5. Add email verification for new users. 6. Implement server-side cart sync with database. 7. Add rate limiting and security hardening. 8. Set up error monitoring (Sentry).')

# ─── SAVE ───
output = r'C:\.vscode\1\Viva_Voce_80_Questions_Answers.pdf'
pdf.output(output)
print(f'PDF saved to: {output}')
print(f'Total pages: {pdf.page_no()}')
