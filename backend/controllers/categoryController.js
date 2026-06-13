const Category = require('../models/Category');

const getCategories = async (req, res) => {
  const categories = await Category.find({});
  return res.json({ categories });
};

module.exports = { getCategories };
