const Coupon = require('../models/Coupon');

const getCoupons = async (req, res) => {
  const coupons = await Coupon.find({ isActive: true });
  res.json(coupons);
};

const validateCoupon = async (req, res) => {
  const { code } = req.body;
  const coupon = await Coupon.findOne({ code: code.toUpperCase(), isActive: true });
  if (!coupon) return res.status(404).json({ message: 'Invalid coupon' });
  if (coupon.expiresAt && new Date(coupon.expiresAt) < new Date()) {
    return res.status(400).json({ message: 'Coupon expired' });
  }
  return res.json(coupon);
};

const createCoupon = async (req, res) => {
  const coupon = await Coupon.create(req.body);
  res.status(201).json(coupon);
};

module.exports = { getCoupons, validateCoupon, createCoupon };
