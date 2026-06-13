const Cart = require('../models/Cart');

const getCart = async (req, res) => {
  const cart = await Cart.findOne({ user: req.user._id }).populate('items.product');
  if (cart) return res.json(cart);
  return res.json({ items: [] });
};

const addToCart = async (req, res) => {
  const { product, qty, name, image, price } = req.body;
  let cart = await Cart.findOne({ user: req.user._id });
  if (!cart) {
    cart = new Cart({ user: req.user._id, items: [] });
  }
  const exist = cart.items.find(item => item.product.toString() === product);
  if (exist) {
    exist.qty += qty;
  } else {
    cart.items.push({ product, name, image, price, qty });
  }
  const updated = await cart.save();
  return res.json(updated);
};

const updateCartItem = async (req, res) => {
  const { qty } = req.body;
  const cart = await Cart.findOne({ user: req.user._id });
  if (cart) {
    const item = cart.items.find(item => item.product.toString() === req.params.id);
    if (item) item.qty = qty;
    const updated = await cart.save();
    return res.json(updated);
  }
  return res.status(404).json({ message: 'Cart not found' });
};

const removeFromCart = async (req, res) => {
  const cart = await Cart.findOne({ user: req.user._id });
  if (cart) {
    cart.items = cart.items.filter(item => item.product.toString() !== req.params.id);
    const updated = await cart.save();
    return res.json(updated);
  }
  return res.status(404).json({ message: 'Cart not found' });
};

module.exports = { getCart, addToCart, updateCartItem, removeFromCart };
