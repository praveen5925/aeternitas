const router = require('express').Router();
const asyncHandler = require('express-async-handler');
const { getCategories } = require('../controllers/categoryController');

router.get('/', asyncHandler(getCategories));

module.exports = router;
