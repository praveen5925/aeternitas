const router = require('express').Router();
const asyncHandler = require('express-async-handler');
const { getProducts, getProductById, getFeaturedProducts, getBestSellers, createProduct, updateProduct, deleteProduct } = require('../controllers/productController');
const { protect, admin } = require('../middleware/auth');

router.get('/', asyncHandler(getProducts));
router.get('/featured', asyncHandler(getFeaturedProducts));
router.get('/bestsellers', asyncHandler(getBestSellers));
router.route('/:id').get(asyncHandler(getProductById)).put(protect, admin, asyncHandler(updateProduct)).delete(protect, admin, asyncHandler(deleteProduct));
router.post('/', protect, admin, asyncHandler(createProduct));

module.exports = router;
