const router = require('express').Router();
const asyncHandler = require('express-async-handler');
const { registerUser, authUser, getUserProfile, updateUserProfile } = require('../controllers/authController');
const { protect } = require('../middleware/auth');

router.post('/register', asyncHandler(registerUser));
router.post('/login', asyncHandler(authUser));
router.route('/profile').get(protect, asyncHandler(getUserProfile)).put(protect, asyncHandler(updateUserProfile));

module.exports = router;
