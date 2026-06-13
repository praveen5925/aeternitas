const router = require('express').Router();
const asyncHandler = require('express-async-handler');
const { getCart, addToCart, updateCartItem, removeFromCart } = require('../controllers/cartController');
const { protect } = require('../middleware/auth');

router.get('/', protect, asyncHandler(getCart));
router.post('/', protect, asyncHandler(addToCart));
router.route('/:id').put(protect, asyncHandler(updateCartItem)).delete(protect, asyncHandler(removeFromCart));

module.exports = router;
