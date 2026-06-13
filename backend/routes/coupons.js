const router = require('express').Router();
const asyncHandler = require('express-async-handler');
const { getCoupons, validateCoupon, createCoupon } = require('../controllers/couponController');
const { protect, admin } = require('../middleware/auth');

router.get('/', asyncHandler(getCoupons));
router.post('/validate', protect, asyncHandler(validateCoupon));
router.post('/', protect, admin, asyncHandler(createCoupon));

module.exports = router;
