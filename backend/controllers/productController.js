const Product = require('../models/Product');
const Category = require('../models/Category');

const getProducts = async (req, res) => {
  const pageSize = 12;
  const page = Number(req.query.pageNumber) || 1;
  const keyword = req.query.keyword
    ? { name: { $regex: req.query.keyword, $options: 'i' } }
    : {};
  let categoryFilter = {};
  if (req.query.category) {
    const cat = await Category.findOne({ name: { $regex: new RegExp('^' + req.query.category + '$', 'i') } });
    if (cat) categoryFilter = { category: cat._id };
    else categoryFilter = { category: req.query.category };
  }
  const count = await Product.countDocuments({ ...keyword, ...categoryFilter });
  const products = await Product.find({ ...keyword, ...categoryFilter })
    .populate('category', 'name slug')
    .limit(pageSize).skip(pageSize * (page - 1));
  res.json({ products, page, pages: Math.ceil(count / pageSize), count });
};

const getProductById = async (req, res) => {
  const product = await Product.findById(req.params.id).populate('category', 'name slug');
  if (product) return res.json(product);
  return res.status(404).json({ message: 'Product not found' });
};

const getFeaturedProducts = async (req, res) => {
  const products = await Product.find({ isFeatured: true }).populate('category', 'name');
  res.json(products);
};

const getBestSellers = async (req, res) => {
  const products = await Product.find({ isBestSeller: true }).populate('category', 'name');
  res.json(products);
};

const createProduct = async (req, res) => {
  const product = new Product(req.body);
  const created = await product.save();
  res.status(201).json(created);
};

const updateProduct = async (req, res) => {
  const product = await Product.findById(req.params.id);
  if (product) {
    Object.assign(product, req.body);
    const updated = await product.save();
    return res.json(updated);
  }
  return res.status(404).json({ message: 'Product not found' });
};

const deleteProduct = async (req, res) => {
  const product = await Product.findById(req.params.id);
  if (product) { await product.deleteOne(); return res.json({ message: 'Product removed' }); }
  return res.status(404).json({ message: 'Product not found' });
};

module.exports = {
  getProducts, getProductById, getFeaturedProducts, getBestSellers,
  createProduct, updateProduct, deleteProduct,
};
