const Review = require('../models/Review');
const Product = require('../models/Product');

const createReview = async (req, res) => {
  const { rating, comment } = req.body;
  const product = await Product.findById(req.params.id);
  if (!product) return res.status(404).json({ message: 'Product not found' });

  const already = await Review.findOne({ user: req.user._id, product: req.params.id });
  if (already) return res.status(400).json({ message: 'Already reviewed' });

  const review = await Review.create({
    user: req.user._id, product: req.params.id,
    rating: Number(rating), comment, name: req.user.name, avatar: req.user.avatar,
  });

  const reviews = await Review.find({ product: req.params.id });
  product.rating = reviews.reduce((acc, r) => acc + r.rating, 0) / reviews.length;
  product.numReviews = reviews.length;
  await product.save();

  return res.status(201).json(review);
};

const getProductReviews = async (req, res) => {
  const reviews = await Review.find({ product: req.params.id });
  res.json(reviews);
};

module.exports = { createReview, getProductReviews };
