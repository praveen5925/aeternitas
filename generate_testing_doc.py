from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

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

def add_para(text, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=6):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.5
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(size)
    run.bold = bold
    return p

def add_bullet(text, bold_prefix="", level=0):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.line_spacing = 1.5
    if bold_prefix:
        r = p.add_run(bold_prefix)
        r.bold = True
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
    r = p.add_run(text)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)
    return p

def add_table_with_data(headers, rows):
    table = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.bold = True
                run.font.name = 'Times New Roman'
                run.font.size = Pt(10)
    for r_idx, row_data in enumerate(rows):
        for c_idx, val in enumerate(row_data):
            cell = table.rows[r_idx + 1].cells[c_idx]
            cell.text = str(val)
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(10)
    doc.add_paragraph()
    return table

def add_screenshot_placeholder(description):
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(f'[Screenshot: {description}]')
    run.font.name = 'Times New Roman'
    run.font.size = Pt(11)
    run.italic = True
    run.font.color.rgb = RGBColor(100, 100, 100)
    doc.add_paragraph()

# ==================== CHAPTER: TESTING AND DEBUGGING ====================

add_heading_custom('7. TESTING AND DEBUGGING', level=1)

add_heading_custom('7.1 Testing Approach', level=2, align=WD_ALIGN_PARAGRAPH.LEFT)

add_para(
    "The AETERNITAS platform was tested using a combination of manual testing, API endpoint validation, "
    "and frontend component verification. Due to the project's academic scope, primary focus was placed on "
    "functional testing of all user flows and admin operations. Each module was tested independently and "
    "then integrated to ensure seamless interaction between components."
)

add_heading_custom('7.2 Manual Testing Scenarios', level=2, align=WD_ALIGN_PARAGRAPH.LEFT)

add_heading_custom('7.2.1 Authentication Module', level=3, align=WD_ALIGN_PARAGRAPH.LEFT)

add_table_with_data(
    ['Test Case', 'Steps', 'Expected Result', 'Status'],
    [
        ['User Registration', 'Navigate to /register, fill name/email/password, submit', 'User created, redirected to login, toast shown', 'Pass'],
        ['Registration - Password Mismatch', 'Enter different passwords in password and confirm fields', 'Form does not submit, no error shown (known limitation)', 'Fail'],
        ['Successful Login', 'Enter registered email + correct password', 'Redirect to home, user name shown in navbar', 'Pass'],
        ['Login - Wrong Password', 'Enter wrong password', 'Error toast "Invalid email or password"', 'Pass'],
        ['Admin Login', 'Login with admin@aeternitas.com / admin123', 'Admin link appears in navbar dropdown', 'Pass'],
    ]
)

add_heading_custom('7.2.2 Product Browsing', level=3, align=WD_ALIGN_PARAGRAPH.LEFT)

add_table_with_data(
    ['Test Case', 'Steps', 'Expected Result', 'Status'],
    [
        ['View All Products', 'Navigate to /products', 'Grid of product cards with images, prices, ratings', 'Pass'],
        ['Filter by Category', 'Click a category filter', 'Products filtered to selected category only', 'Pass'],
        ['Sort Products', 'Select sort option (price, rating, etc.)', 'Products reordered accordingly', 'Pass'],
        ['Search Products', 'Type in search bar, press Enter', 'Products matching query displayed', 'Pass'],
        ['Product Details', 'Click a product card', 'Product details page with images, description, price', 'Pass'],
        ['Image Zoom', 'Hover over product image on detail page', 'Zoom lens effect magnifies image area', 'Pass'],
    ]
)

add_heading_custom('7.2.3 Cart Operations', level=3, align=WD_ALIGN_PARAGRAPH.LEFT)

add_table_with_data(
    ['Test Case', 'Steps', 'Expected Result', 'Status'],
    [
        ['Add to Cart', 'Click "Add to Cart" on product detail', 'Cart count updates, toast confirmation shown', 'Pass'],
        ['Update Quantity', 'Increase/decrease quantity in cart page', 'Subtotal and total recalculated with GST', 'Pass'],
        ['Remove Item', 'Click delete icon on cart item', 'Item removed, totals updated', 'Pass'],
        ['Empty Cart', 'Remove all items', 'Empty cart message displayed with "Shop Now" link', 'Pass'],
        ['Proceed to Checkout', 'Click "Proceed to Checkout"', 'Redirect to /checkout (if logged in) or login prompt', 'Pass'],
    ]
)

add_heading_custom('7.2.4 Checkout and Payment', level=3, align=WD_ALIGN_PARAGRAPH.LEFT)

add_table_with_data(
    ['Test Case', 'Steps', 'Expected Result', 'Status'],
    [
        ['Step 1 - Shipping', 'Fill address, click Next', 'Proceed to Step 2 - Order Review', 'Pass'],
        ['Step 2 - Order Review', 'Review items, click Place Order', 'Razorpay payment dialog opens', 'Pass'],
        ['Successful Payment', 'Complete Razorpay test payment', 'Order confirmed, cart cleared, redirect to success', 'Pass'],
        ['Payment Failure', 'Cancel Razorpay dialog', 'Order not created, user returns to checkout', 'Pass'],
    ]
)

add_para(
    "Note: Razorpay integration requires live API keys in production. In development mode, Razorpay's test mode "
    "uses predefined test card numbers (e.g., 4111 1111 1111 1111, expiry any future date, CVV 123)."
)

add_heading_custom('7.2.5 Admin Panel', level=3, align=WD_ALIGN_PARAGRAPH.LEFT)

add_table_with_data(
    ['Test Case', 'Steps', 'Expected Result', 'Status'],
    [
        ['View Dashboard', 'Navigate to /admin', 'Stats cards (total users, orders, revenue) displayed', 'Pass'],
        ['Add Product', 'Fill product form, submit', 'Product appears in table and on storefront', 'Pass'],
        ['Edit Product', 'Click edit on a product row', 'Form pre-filled, update saves changes', 'Pass'],
        ['Delete Product', 'Click delete on a product row', 'Product removed from table and storefront', 'Pass'],
        ['Mark Order Delivered', 'Click "Mark Delivered" on order', 'Order status updated to Delivered', 'Pass'],
        ['View Analytics', 'Navigate to admin dashboard', 'Metrics showing platform performance', 'Pass'],
    ]
)

add_heading_custom('7.3 API Testing (Backend Endpoints)', level=2, align=WD_ALIGN_PARAGRAPH.LEFT)

add_para(
    "All API endpoints were tested using Postman and browser developer tools. The following endpoints "
    "were verified with appropriate HTTP methods, request bodies, headers, and authentication tokens."
)

add_heading_custom('7.3.1 Authentication Endpoints', level=3, align=WD_ALIGN_PARAGRAPH.LEFT)

add_table_with_data(
    ['Endpoint', 'Method', 'Expected Status', 'Description'],
    [
        ['/api/users/register', 'POST', '201 Created', 'Register a new user'],
        ['/api/users/register (duplicate email)', 'POST', '400 Bad Request', 'Duplicate email validation'],
        ['/api/users/login (valid)', 'POST', '200 OK', 'Successful login returns JWT'],
        ['/api/users/login (invalid)', 'POST', '401 Unauthorized', 'Invalid credentials rejected'],
        ['/api/users/profile (with token)', 'GET', '200 OK', 'Returns authenticated user profile'],
        ['/api/users/profile (no token)', 'GET', '401 Unauthorized', 'Missing token rejected'],
    ]
)

add_heading_custom('7.3.2 Product Endpoints', level=3, align=WD_ALIGN_PARAGRAPH.LEFT)

add_table_with_data(
    ['Endpoint', 'Method', 'Expected Status', 'Description'],
    [
        ['/api/products', 'GET', '200 OK', 'Returns all products with pagination'],
        ['/api/products/:id', 'GET', '200 OK', 'Returns single product by ID'],
        ['/api/products/:id (invalid)', 'GET', '404 Not Found', 'Non-existent product ID'],
        ['/api/products (admin)', 'POST', '201 Created', 'Admin creates a product'],
        ['/api/products/:id (admin)', 'PUT', '200 OK', 'Admin updates a product'],
        ['/api/products/:id (admin)', 'DELETE', '200 OK', 'Admin deletes a product'],
        ['/api/products (non-admin)', 'POST', '401/403', 'Unauthorized user rejected'],
    ]
)

add_heading_custom('7.3.3 Order Endpoints', level=3, align=WD_ALIGN_PARAGRAPH.LEFT)

add_table_with_data(
    ['Endpoint', 'Method', 'Expected Status', 'Description'],
    [
        ['/api/orders (authenticated)', 'POST', '201 Created', 'Place a new order'],
        ['/api/orders (admin)', 'GET', '200 OK', 'Admin views all orders'],
        ['/api/orders (user)', 'GET', '200 OK', 'User views own orders'],
        ['/api/orders/:id (owner/admin)', 'GET', '200 OK', 'View specific order details'],
        ['/api/orders/:id/deliver (admin)', 'PUT', '200 OK', 'Mark order as delivered'],
    ]
)

add_heading_custom('7.3.4 Other Endpoints', level=3, align=WD_ALIGN_PARAGRAPH.LEFT)

add_para(
    "Categories, Cart, Wishlist, Reviews, and Coupons endpoints were also tested with full CRUD operations. "
    "Each endpoint was verified with appropriate authentication headers, payload validation, and error handling. "
    "The centralized error handler in backend/middleware/errorMiddleware.js returns structured JSON responses "
    "with appropriate HTTP status codes for all error scenarios."
)

add_heading_custom('7.4 Debugging Methodology', level=2, align=WD_ALIGN_PARAGRAPH.LEFT)

add_heading_custom('7.4.1 Backend Debugging', level=3, align=WD_ALIGN_PARAGRAPH.LEFT)

add_bullet("", bold_prefix="Console Logging: ")
add_para(
    "Strategic console.log() statements were placed in controller functions to trace request data, "
    "database queries, and error objects during development.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="Postman: ")
add_para(
    "API endpoints were tested individually with various payload combinations to isolate issues and "
    "verify expected behavior for both success and error scenarios.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="MongoDB Compass: ")
add_para(
    "Direct database inspection was performed to verify document structure, field types, and reference "
    "integrity between collections. Index usage and query performance were also monitored.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="Error Handler Middleware: ")
add_para(
    "Centralized error handling in backend/middleware/errorMiddleware.js catches all unhandled exceptions "
    "and returns structured JSON responses with appropriate HTTP status codes, preventing server crashes.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="Nodemon: ")
add_para(
    "Automatic server restart on file changes during development provided rapid feedback during debugging cycles.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_heading_custom('7.4.2 Frontend Debugging', level=3, align=WD_ALIGN_PARAGRAPH.LEFT)

add_bullet("", bold_prefix="React Developer Tools: ")
add_para(
    "Component hierarchy, props, and state were inspected in real-time to identify rendering issues "
    "and incorrect prop passing.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="Redux DevTools: ")
add_para(
    "Action dispatches and state mutations were traced for authSlice and cartSlice to verify correct "
    "state transitions and side effects.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="Browser Console (Network Tab): ")
add_para(
    "API request/response cycles, status codes, payload sizes, and response times were inspected "
    "to identify network-related issues and backend errors.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="Vite Dev Server: ")
add_para(
    "Hot Module Replacement (HMR) provided instant feedback on code changes, eliminating the need "
    "for manual page refreshes during frontend development.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_heading_custom('7.5 Known Issues and Limitations', level=2, align=WD_ALIGN_PARAGRAPH.LEFT)

add_para(
    "The following issues were identified during testing and remain as known limitations in the current version:"
)

add_bullet("", bold_prefix="1. Password Mismatch Silent Failure (Register.jsx:18): ")
add_para(
    "When passwords do not match in the registration form, the function exits early with return; "
    "without displaying any error message to the user. The user sees no feedback and remains on the "
    "registration page, which causes confusion. Fix: Add a state variable for error messaging and "
    "display it conditionally in the JSX.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="2. Generic Registration Error (authSlice.js:22): ")
add_para(
    "If the backend is unreachable or any error occurs during registration, the catch block sets the "
    "error to 'Registration failed' regardless of the actual cause. This hides network errors, server "
    "errors, and validation errors behind a single generic message. Fix: Pass the actual error message "
    "from the rejected action payload.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="3. No Loading State During Registration: ")
add_para(
    "After clicking the Register button, there is no visual indicator (spinner or disabled button) "
    "while the API call is in progress. Users may click multiple times, causing duplicate requests. "
    "Fix: Add a loading state that disables the button and shows a spinner during the API call.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="4. Cart Persistence on Logout: ")
add_para(
    "Cart data stored in localStorage is not cleared when the user logs out. If a new user logs in "
    "on the same device, they will see the previous user's cart items. Fix: Dispatch clearCart() "
    "in the logout thunk.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="5. Product Image Upload: ")
add_para(
    "The current admin panel uses URL text input for product images rather than file upload. Images "
    "must be hosted externally (Cloudinary) and the URL pasted manually. Fix: Integrate a file upload "
    "widget using the Cloudinary Upload API or multer for local uploads.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="6. Responsive Layout Gaps: ")
add_para(
    "Some pages (Admin Products table, Checkout steps) have layout shifts on mobile viewports below "
    "768px width. Fix: Add responsive Tailwind breakpoints and test on actual mobile devices.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="7. No Email Verification: ")
add_para(
    "The registration flow does not include email verification. Any user can register with any email "
    "address without confirmation. Fix: Implement a verification token flow using Nodemailer.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="8. Missing Input Validation on Checkout: ")
add_para(
    "The shipping address form in the Checkout page accepts empty fields without client-side validation. "
    "Empty addresses are stored in the database. Fix: Add required attribute and regex validation on "
    "all address fields.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_heading_custom('7.6 Test Environment', level=2, align=WD_ALIGN_PARAGRAPH.LEFT)

add_table_with_data(
    ['Component', 'Version'],
    [
        ['Node.js', '18.x or higher'],
        ['MongoDB', '6.x or higher'],
        ['React', '18.x'],
        ['Vite', '5.x'],
        ['Razorpay Test Mode', 'Enabled'],
        ['Browser', 'Chrome 120+, Firefox 121+'],
        ['Operating System', 'Windows 11 / Ubuntu 22.04'],
    ]
)

add_heading_custom('7.7 Recommendations for Production', level=2, align=WD_ALIGN_PARAGRAPH.LEFT)

add_para(
    "The following recommendations are suggested for taking the platform from an academic prototype to a production-ready system:"
)

add_bullet("", bold_prefix="1. Automated Testing Framework: ")
add_para(
    "Integrate Jest and React Testing Library for unit and integration tests on both frontend and "
    "backend. Aim for minimum 80% code coverage across all modules.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="2. End-to-End Testing: ")
add_para(
    "Use Cypress for end-to-end testing covering complete user flows including registration, product "
    "browsing, cart management, checkout, payment, and admin operations.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="3. CI/CD Pipeline: ")
add_para(
    "Implement continuous integration and deployment using GitHub Actions to automatically run tests "
    "on every push and deploy to a staging environment on successful test execution.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="4. Rate Limiting: ")
add_para(
    "Add rate limiting on authentication endpoints (login, register) to prevent brute-force attacks "
    "and credential stuffing. Libraries like express-rate-limit can be used.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="5. Environment Configuration: ")
add_para(
    "Use environment-specific configuration files (.env.development, .env.production) for API keys, "
    "database URIs, and payment gateway credentials. Never commit secrets to version control.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="6. API Monitoring: ")
add_para(
    "Set up automated API testing and monitoring using Supertest or Postman monitors to detect "
    "regressions and downtime proactively.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="7. Performance Testing: ")
add_para(
    "Conduct load testing using tools like Apache JMeter or k6 to determine system behavior under "
    "concurrent user loads and identify bottlenecks in database queries and API responses.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_bullet("", bold_prefix="8. Security Audit: ")
add_para(
    "Perform a comprehensive security audit including penetration testing, XSS/CSRF vulnerability "
    "assessment, and dependency vulnerability scanning using npm audit or Snyk.",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY
)

add_heading_custom('7.8 Summary', level=2, align=WD_ALIGN_PARAGRAPH.LEFT)

add_para(
    "This chapter presented the comprehensive testing and debugging approach for the AETERNITAS luxury "
    "jewellery e-commerce platform. A total of 26 manual test cases were executed across authentication, "
    "product browsing, cart operations, checkout and payment, and admin panel modules. The majority of "
    "test cases passed successfully, with 8 known issues documented along with their root causes and "
    "recommended fixes. API endpoint testing covered all 18 RESTful endpoints with appropriate HTTP methods "
    "and authentication levels. The debugging methodology employed both backend tools (Postman, MongoDB "
    "Compass, console logging) and frontend tools (React DevTools, Redux DevTools, browser network "
    "inspector) to identify and resolve issues during development. The chapter concluded with "
    "recommendations for production readiness, including automated testing frameworks, CI/CD pipelines, "
    "security hardening, and performance testing."
)

# ==================== SAVE ====================
output_path = r'C:\.vscode\1\7_Testing_and_Debugging.docx'
doc.save(output_path)
print(f'Document saved to: {output_path}')
print(f'Approximate pages: ~10-12')
