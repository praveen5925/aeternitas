from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('Helvetica', 'B', 16)
        self.set_text_color(26, 26, 46)
        self.cell(0, 12, 'AETERNITAS - Product Management Guide', align='C', new_x='LMARGIN', new_y='NEXT')
        self.line(10, 20, 200, 20)
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(128)
        self.cell(0, 10, f'Page {self.page_no()}/{{nb}}', align='C')

    def section_title(self, num, title):
        self.set_font('Helvetica', 'B', 13)
        self.set_text_color(128, 0, 32)
        self.cell(0, 10, f'{num}. {title}', new_x='LMARGIN', new_y='NEXT')
        self.ln(2)

    def sub_title(self, title):
        self.set_font('Helvetica', 'B', 11)
        self.set_text_color(26, 26, 46)
        self.cell(0, 8, title, new_x='LMARGIN', new_y='NEXT')
        self.ln(1)

    def body_text(self, text):
        self.set_font('Helvetica', '', 10)
        self.set_text_color(51, 51, 51)
        self.multi_cell(0, 6, text)
        self.ln(2)

    def bullet(self, text, bold_prefix=''):
        self.set_font('Helvetica', '', 10)
        self.set_text_color(51, 51, 51)
        x = self.get_x()
        self.cell(6, 6, '-')
        if bold_prefix:
            self.set_font('Helvetica', 'B', 10)
            self.set_text_color(26, 26, 46)
            self.write(6, bold_prefix)
            self.set_font('Helvetica', '', 10)
            self.set_text_color(51, 51, 51)
        self.multi_cell(0, 6, text)
        self.ln(1)

    def code_block(self, text):
        self.set_font('Courier', '', 9)
        self.set_text_color(26, 26, 46)
        self.set_fill_color(245, 245, 245)
        self.set_draw_color(200, 200, 200)
        y = self.get_y()
        self.rect(15, y, 180, 6, style='')
        self.multi_cell(0, 5, text, fill=True)
        self.ln(3)

    def table_row(self, cells, bold=False, fill=False):
        self.set_font('Helvetica', 'B' if bold else '', 9)
        self.set_text_color(26 if bold else 51, 26 if bold else 51, 46 if bold else 51)
        if fill:
            self.set_fill_color(245, 242, 235)
        col_w = [35, 50, 85]
        for i, cell in enumerate(cells):
            self.cell(col_w[i], 7, cell, border=1, fill=fill)
        self.ln()


pdf = PDF()
pdf.alias_nb_pages()
pdf.set_auto_page_break(auto=True, margin=20)
pdf.add_page()

# Title
pdf.set_font('Helvetica', 'B', 20)
pdf.set_text_color(212, 175, 55)
pdf.cell(0, 15, 'How to Add Products', align='C', new_x='LMARGIN', new_y='NEXT')
pdf.set_font('Helvetica', '', 11)
pdf.set_text_color(128)
pdf.cell(0, 8, 'Complete step-by-step guide for the AETERNITAS platform', align='C', new_x='LMARGIN', new_y='NEXT')
pdf.ln(8)

# 1. Product Structure
pdf.section_title('1', 'Understanding the Product Structure')
pdf.body_text('Each product in the database has the following fields. Understanding these helps you know what data to provide.')

# Table header
pdf.table_row(['Field', 'Example Value', 'Purpose'], bold=True, fill=True)
rows = [
    ['name', '"Gold Necklace"', 'Display name on the site'],
    ['category', '<Category ObjectId>', 'Links product to a category'],
    ['images[]', '["url1.jpg"]', 'Product photos (URLs)'],
    ['description', '"Elegant 22K..."', 'Detailed product description'],
    ['price', '45000', 'Selling price in INR'],
    ['originalPrice', '55000', 'For showing discount %'],
    ['metal', '"Gold"', 'Metal type filter'],
    ['purity', '"22K"', 'Gold purity level'],
    ['weight', '"15g"', 'Item weight display'],
    ['rating', '4.5', 'Average rating (auto)'],
    ['stock', '10', 'Available quantity'],
    ['isFeatured', 'true/false', 'Shows in Featured section'],
    ['isBestSeller', 'true/false', 'Shows in Best Sellers'],
]
for r in rows:
    pdf.table_row(r)
pdf.ln(5)

# 2. Prerequisites
pdf.section_title('2', 'Prerequisites Before Adding Products')
pdf.body_text('Make sure these three things are ready before you begin:')
pdf.bullet('MongoDB must be running locally on your machine.')
pdf.bullet('Backend server must be running (port 5000).')
pdf.bullet('You need at least one category in the database. Products must link to a category by its MongoDB _id.')
pdf.ln(3)

# 3. Method 1: Admin Dashboard
pdf.section_title('3', 'Method 1: Via Admin Dashboard (Recommended)')
pdf.body_text('This is the easiest method. No API tools needed - just your browser.')

pdf.sub_title('Step 3.1: Start the Backend')
pdf.code_block('cd C:\\.vscode\\1\\backend\nnpm start')
pdf.body_text('The server will start on http://localhost:5000')

pdf.sub_title('Step 3.2: Start the Frontend')
pdf.code_block('cd C:\\.vscode\\1\\frontend\nnpm run dev')
pdf.body_text('The app will open on http://localhost:3000')

pdf.sub_title('Step 3.3: Login as Admin')
pdf.body_text('Go to http://localhost:3000/login and enter:')
pdf.bullet('Email: admin@aeternitas.com')
pdf.bullet('Password: admin123')
pdf.body_text('After login, the navbar will show your name. Click your profile icon to see the "Admin" link.')

pdf.sub_title('Step 3.4: Open Admin Dashboard')
pdf.body_text('Click your profile icon (top-right) then click "Admin". You will see the admin dashboard with statistics cards and quick actions.')

pdf.sub_title('Step 3.5: Go to Products Management')
pdf.body_text('Under "Quick Actions", click "Manage Products". This opens the product management page.')

pdf.sub_title('Step 3.6: Click "Add Product"')
pdf.body_text('Click the "Add Product" button at the top-right. A form will appear with these fields:')

pdf.bullet('Name - Any product name (e.g., "Gold Diamond Necklace")')
pdf.bullet('Description - Full product description text')
pdf.bullet('Price - Numeric price in INR (e.g., 45000)')
pdf.bullet('Stock - Available quantity (e.g., 10)')
pdf.bullet('Metal - Select from dropdown: Gold, Rose Gold, White Gold, Platinum, Silver')
pdf.bullet('Category ID - The MongoDB _id of an existing category')

pdf.sub_title('Step 3.7: Get a Category ID')
pdf.body_text('You need a valid category ID to link the product. Two ways to get one:')
pdf.bullet('MongoDB Compass: Open the "aeternitas" database, go to "categories" collection, and copy any _id value.')
pdf.bullet('API: Send GET request to http://localhost:5000/api/products - the response includes populated category data.')

pdf.sub_title('Step 3.8: Submit the Form')
pdf.body_text('Click "Create Product". The system sends a POST request to /api/products with your JWT token. If successful, the product appears in the table and on the live site.')
pdf.ln(5)

# 4. Method 2: Via API
pdf.section_title('4', 'Method 2: Via API / Postman')
pdf.body_text('For developers who prefer testing APIs directly. First, get your JWT token by logging in.')

pdf.sub_title('Step 4.1: Get JWT Token')
pdf.code_block('POST http://localhost:5000/api/auth/login\nContent-Type: application/json\n\n{\n  "email": "admin@aeternitas.com",\n  "password": "admin123"\n}')
pdf.body_text('Copy the "token" value from the response.')

pdf.sub_title('Step 4.2: Create a Product')
pdf.code_block('POST http://localhost:5000/api/products\nAuthorization: Bearer <your_token>\nContent-Type: application/json\n\n{\n  "name": "Gold Necklace",\n  "category": "<category_id>",\n  "images": ["https://example.com/image.jpg"],\n  "description": "Beautiful 22K gold necklace",\n  "price": 45000,\n  "originalPrice": 55000,\n  "metal": "Gold",\n  "purity": "22K",\n  "weight": "15g",\n  "stock": 10,\n  "isFeatured": true,\n  "isBestSeller": false\n}')

pdf.sub_title('Step 4.3: Verify Product was Added')
pdf.code_block('GET http://localhost:5000/api/products')
pdf.body_text('This returns all products with populated category names. Your new product should appear in the list.')
pdf.ln(3)

# 5. Other API Endpoints
pdf.section_title('5', 'Other Useful API Endpoints')
pdf.bullet('GET /api/products - Lists all products (no auth needed)')
pdf.bullet('GET /api/products/featured - Returns featured products only')
pdf.bullet('GET /api/products/bestsellers - Returns best seller products only')
pdf.bullet('GET /api/products/:id - Get a single product by ID')
pdf.bullet('PUT /api/products/:id - Update a product (admin only)')
pdf.bullet('DELETE /api/products/:id - Delete a product (admin only)')
pdf.ln(3)

# 6. Method 3: Seed File
pdf.section_title('6', 'Method 3: Via Seed File')
pdf.body_text('For bulk inserting sample data. Edit backend/seed.js and add product objects to the "products" array.')
pdf.ln(2)

pdf.sub_title('Important Warning:')
pdf.set_font('Helvetica', 'B', 10)
pdf.set_text_color(200, 0, 0)
pdf.multi_cell(0, 6, 'Running node seed.js will WIPE all existing data and re-insert everything from scratch.')
pdf.ln(2)

pdf.sub_title('Command:')
pdf.code_block('cd C:\\.vscode\\1\\backend\nnode seed.js')
pdf.ln(3)

# 7. What Happens After Adding?
pdf.section_title('7', 'What Happens After Adding a Product?')
pdf.body_text('Once a product is created:')
pdf.bullet('It appears in the response of GET /api/products.')
pdf.bullet('If isFeatured: true, it shows in the "Featured Collections" section on the home page.')
pdf.bullet('If isBestSeller: true, it shows in the "Most Loved Pieces" section.')
pdf.bullet('The product listing page (/products) displays it in the grid.')
pdf.bullet('Users can click the product to view details, add it to cart, and purchase it.')
pdf.ln(3)

# 8. Key Reminders
pdf.section_title('8', 'Key Reminders')
pdf.bullet('','Only admin users can add, edit, or delete products. The backend checks isAdmin: true on the JWT token.')
pdf.bullet('','The default admin credentials from the seed file are: admin@aeternitas.com / admin123')
pdf.bullet('','Products must have a valid category ID. Create categories first if none exist.')
pdf.bullet('','Images are optional URL strings - use Cloudinary URLs, Unsplash, or any hosted image link.')
pdf.bullet('','For the "Add Product" form in the admin panel, images are not handled in the current form - you can add them via API with the images[] field.')

pdf.output(r'C:\.vscode\1\How_to_Add_Products_Guide.pdf')
print('PDF generated successfully!')
