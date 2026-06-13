const router = require('express').Router();
const asyncHandler = require('express-async-handler');
const { getWishlist, toggleWishlist } = require('../controllers/wishlistController');
const { protect } = require('../middleware/auth');

router.get('/', protect, asyncHandler(getWishlist));
router.post('/', protect, asyncHandler(toggleWishlist));

module.exports = router;
