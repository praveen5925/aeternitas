const router = require('express').Router();
const asyncHandler = require('express-async-handler');
const { createReview, getProductReviews } = require('../controllers/reviewController');
const { protect } = require('../middleware/auth');

router.get('/:id', asyncHandler(getProductReviews));
router.post('/:id', protect, asyncHandler(createReview));

module.exports = router;
