const router = require('express').Router();
const asyncHandler = require('express-async-handler');
const { addOrderItems, getOrderById, getMyOrders, getOrders, updateOrderToPaid, updateOrderToDelivered, createRazorpayOrder } = require('../controllers/orderController');
const { protect, admin } = require('../middleware/auth');

router.post('/', protect, asyncHandler(addOrderItems));
router.get('/myorders', protect, asyncHandler(getMyOrders));
router.get('/', protect, admin, asyncHandler(getOrders));
router.post('/razorpay', protect, asyncHandler(createRazorpayOrder));
router.route('/:id').get(protect, asyncHandler(getOrderById));
router.put('/:id/pay', protect, asyncHandler(updateOrderToPaid));
router.put('/:id/deliver', protect, admin, asyncHandler(updateOrderToDelivered));

module.exports = router;
