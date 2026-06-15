const mongoose = require('mongoose');
const dotenv = require('dotenv');
const bcrypt = require('bcryptjs');
const User = require('./models/User');
const Category = require('./models/Category');
const Product = require('./models/Product');

dotenv.config();

const seed = async () => {
  console.log('Seeding database...');

  await User.deleteMany({});
  await Category.deleteMany({});
  await Product.deleteMany({});

  const admin = await User.create({
    name: 'Praveen', email: 'ironman.056881@gmail.com',
    password: 'patanahi01', isAdmin: true, isVerified: true,
  });

  const user = await User.create({
    name: 'Priya Sharma', email: 'priya@test.com',
    password: 'test123', isVerified: true,
  });

  const categoryData = [
    { name: 'Bridal Sets', image: 'https://images.unsplash.com/photo-1605100804763-247f67b3557e?w=400' },
    { name: 'Necklaces', image: 'https://images.unsplash.com/photo-1515562141589-67f0d123c9b1?w=400' },
    { name: 'Earrings', image: 'https://images.unsplash.com/photo-1535632066927-ab7c8ab60908?w=400' },
    { name: 'Rings', image: 'https://images.unsplash.com/photo-1605100804763-247f67b3557e?w=400' },
    { name: 'Bangles', image: 'https://images.unsplash.com/photo-1603975213740-c0ed7f09dcd0?w=400' },
    { name: 'Temple Jewelry', image: 'https://images.unsplash.com/photo-1601979036125-f7ed9bb853b2?w=400' },
    { name: 'Pearls', image: 'https://images.unsplash.com/photo-1611591437281-460bfbe1220a?w=400' },
    { name: 'Diamond Collection', image: 'https://images.unsplash.com/photo-1605100804763-247f67b3557e?w=400' },
  ].map(c => ({ ...c, slug: c.name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/(^-|-$)/g, '') }));
  const categories = await Category.insertMany(categoryData);

  const products = [
    { name: 'Royal Diamond Necklace', category: categories[1]._id, price: 245000, originalPrice: 285000, images: ['https://images.unsplash.com/photo-1599643478518-a784e5dc4c8f?w=500'], description: 'Exquisite diamond necklace with 18K gold setting.', metal: 'Gold', purity: '18K', weight: '25g', diamondCarat: '5.2', rating: 4.8, numReviews: 24, stock: 5, isFeatured: true, isBestSeller: true },
    { name: 'Gold Temple Necklace', category: categories[0]._id, price: 185000, images: ['https://images.unsplash.com/photo-1601979036125-f7ed9bb853b2?w=500'], description: 'Traditional temple jewelry handcrafted in 22K gold.', metal: 'Gold', purity: '22K', weight: '35g', rating: 4.9, numReviews: 18, stock: 3, isFeatured: true, isBestSeller: true },
    { name: 'Pearl Drop Earrings', category: categories[2]._id, price: 45000, originalPrice: 55000, images: ['https://images.unsplash.com/photo-1535632066927-ab7c8ab60908?w=500'], description: 'Elegant pearl drop earrings in gold.', metal: 'Gold', purity: '18K', weight: '8g', rating: 4.6, numReviews: 31, stock: 10, isFeatured: true },
    { name: 'Solitaire Diamond Ring', category: categories[3]._id, price: 125000, images: ['https://images.unsplash.com/photo-1605100804763-247f67b3557e?w=500'], description: 'Classic solitaire diamond ring in platinum.', metal: 'Platinum', purity: '950', weight: '6g', diamondCarat: '1.5', rating: 4.9, numReviews: 42, stock: 7, isFeatured: true, isBestSeller: true },
    { name: 'Gold Jhumka Earrings', category: categories[2]._id, price: 32000, images: ['https://images.unsplash.com/photo-1611591437281-460bfbe1220a?w=500'], description: 'Traditional gold jhumka with meenakari work.', metal: 'Gold', purity: '22K', weight: '12g', rating: 4.7, numReviews: 56, stock: 15, isFeatured: true, isBestSeller: true },
    { name: 'Rose Gold Bangle Set', category: categories[4]._id, price: 78000, images: ['https://images.unsplash.com/photo-1611591437281-460bfbe1220a?w=500'], description: 'Set of 3 rose gold bangles with floral design.', metal: 'Rose Gold', purity: '18K', weight: '18g', rating: 4.5, numReviews: 22, stock: 8, isFeatured: true },
    { name: 'Diamond Stud Earrings', category: categories[7]._id, price: 65000, images: ['https://images.unsplash.com/photo-1535632066927-ab7c8ab60908?w=500'], description: 'Brilliant diamond studs in white gold.', metal: 'White Gold', purity: '18K', weight: '4g', diamondCarat: '1.0', rating: 4.8, numReviews: 37, stock: 12, isFeatured: true, isBestSeller: true },
    { name: 'Temple Pendant Set', category: categories[5]._id, price: 95000, images: ['https://images.unsplash.com/photo-1601979036125-f7ed9bb853b2?w=500'], description: 'Lakshmi deity pendant with chain.', metal: 'Gold', purity: '22K', weight: '20g', rating: 4.9, numReviews: 15, stock: 4, isFeatured: true },
    { name: 'Gold Mangalsutra', category: categories[0]._id, price: 55000, images: ['https://images.unsplash.com/photo-1599643478518-a784e5dc4c8f?w=500'], description: 'Traditional gold mangalsutra with black beads.', metal: 'Gold', purity: '22K', weight: '16g', rating: 4.7, numReviews: 28, stock: 6, isFeatured: false, isBestSeller: true },
    { name: 'Pearl Choker Necklace', category: categories[6]._id, price: 38000, images: ['https://images.unsplash.com/photo-1515562141589-67f0d123c9b1?w=500'], description: 'Freshwater pearl choker with gold clasp.', metal: 'Gold', purity: '18K', weight: '14g', rating: 4.4, numReviews: 19, stock: 9, isFeatured: true },
  ];

  const allProducts = [
    ...products,
    { name: 'Kundan Chandelier Earrings', category: categories[2]._id, price: 28000, originalPrice: 35000, images: ['/images/img14.jpg'], description: 'Handcrafted Kundan earrings with intricate meenakari work, perfect for weddings.', metal: 'Gold', purity: '22K', weight: '15g', rating: 4.6, numReviews: 12, stock: 8, isFeatured: true },
    { name: 'Antique Gold Necklace Set', category: categories[0]._id, price: 165000, images: ['/images/img17.jpg'], description: 'Traditional antique finish necklace set with matching earrings.', metal: 'Gold', purity: '22K', weight: '40g', rating: 4.7, numReviews: 9, stock: 3, isFeatured: true, isBestSeller: true },
    { name: 'Diamond Halo Ring', category: categories[3]._id, price: 95000, originalPrice: 115000, images: ['/images/img18.jpg'], description: 'Stunning diamond halo ring in rose gold setting.', metal: 'Rose Gold', purity: '18K', weight: '5g', diamondCarat: '1.2', rating: 4.9, numReviews: 33, stock: 6, isFeatured: true, isBestSeller: true },
    { name: 'Gold Filigree Earrings', category: categories[2]._id, price: 22000, images: ['/images/img19.jpg'], description: 'Lightweight filigree earrings with floral motif design.', metal: 'Gold', purity: '18K', weight: '6g', rating: 4.4, numReviews: 21, stock: 14, isFeatured: true },
    { name: 'Pearl & Gold Bracelet', category: categories[4]._id, price: 42000, originalPrice: 52000, images: ['/images/img21.jpg'], description: 'Elegant freshwater pearl bracelet with gold accents.', metal: 'Gold', purity: '18K', weight: '10g', rating: 4.5, numReviews: 16, stock: 11, isFeatured: true },
    { name: 'Gold Hoop Earrings', category: categories[2]._id, price: 18000, images: ['/images/img22.jpg'], description: 'Classic gold hoop earrings with a modern twist.', metal: 'Gold', purity: '22K', weight: '8g', rating: 4.3, numReviews: 45, stock: 20, isFeatured: false, isBestSeller: true },
    { name: 'Bridal Diamond Necklace', category: categories[7]._id, price: 320000, originalPrice: 380000, images: ['/images/img13.jpg'], description: 'Magnificent bridal diamond necklace with emerald accents.', metal: 'White Gold', purity: '18K', weight: '30g', diamondCarat: '6.5', rating: 4.9, numReviews: 8, stock: 2, isFeatured: true, isBestSeller: true },
    { name: 'Engagement Ring Set', category: categories[3]._id, price: 145000, images: ['/images/img15.jpg'], description: 'Beautiful engagement ring set with matching band.', metal: 'Platinum', purity: '950', weight: '7g', diamondCarat: '2.0', rating: 4.8, numReviews: 27, stock: 5, isFeatured: true },
    { name: 'Gold Chain Necklace', category: categories[1]._id, price: 52000, images: ['/images/img16.jpg'], description: 'Premium gold chain necklace with intricate links.', metal: 'Gold', purity: '22K', weight: '22g', rating: 4.6, numReviews: 14, stock: 9, isFeatured: false },
    { name: 'Temple Earrings Collection', category: categories[5]._id, price: 35000, originalPrice: 42000, images: ['/images/img20.jpg'], description: 'Traditional temple design earrings with deity motifs.', metal: 'Gold', purity: '22K', weight: '16g', rating: 4.7, numReviews: 11, stock: 7, isFeatured: true },
  ];
  await Product.insertMany(allProducts.map(p => ({ ...p, slug: p.name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/(^-|-$)/g, '') })));
  console.log('Database seeded!');
};

if (require.main === module) {
  dotenv.config();
  mongoose.connect(process.env.MONGO_URI)
    .then(() => seed())
    .then(() => process.exit(0))
    .catch(err => { console.error(err); process.exit(1); });
}

module.exports = seed;
