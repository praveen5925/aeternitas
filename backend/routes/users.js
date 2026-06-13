const router = require('express').Router();
const asyncHandler = require('express-async-handler');
const { getUsers, deleteUser, getUserById } = require('../controllers/authController');
const { protect, admin } = require('../middleware/auth');

router.get('/', protect, admin, asyncHandler(getUsers));
router.route('/:id').get(protect, admin, asyncHandler(getUserById)).delete(protect, admin, asyncHandler(deleteUser));

module.exports = router;
