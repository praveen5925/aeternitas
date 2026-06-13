const Wishlist = require('../models/Wishlist');

const getWishlist = async (req, res) => {
  const wishlist = await Wishlist.findOne({ user: req.user._id }).populate('products');
  if (wishlist) return res.json(wishlist);
  return res.json({ products: [] });
};

const toggleWishlist = async (req, res) => {
  const { productId } = req.body;
  let wishlist = await Wishlist.findOne({ user: req.user._id });
  if (!wishlist) wishlist = new Wishlist({ user: req.user._id, products: [] });

  const exist = wishlist.products.find(p => p.toString() === productId);
  if (exist) {
    wishlist.products = wishlist.products.filter(p => p.toString() !== productId);
  } else {
    wishlist.products.push(productId);
  }
  const updated = await wishlist.save();
  return res.json(updated);
};

module.exports = { getWishlist, toggleWishlist };
