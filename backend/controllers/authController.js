const User = require('../models/User');
const generateToken = require('../utils/generateToken');

const registerUser = async (req, res) => {
  const { name, email, password } = req.body;
  const exists = await User.findOne({ email });
  if (exists) return res.status(400).json({ message: 'User already exists' });
  const user = await User.create({ name, email, password });
  if (user) {
    return res.status(201).json({
      _id: user._id, name: user.name, email: user.email,
      isAdmin: user.isAdmin, token: generateToken(user._id),
    });
  }
  return res.status(400).json({ message: 'Invalid user data' });
};

const authUser = async (req, res) => {
  const { email, password } = req.body;
  const user = await User.findOne({ email });
  if (user && (await user.matchPassword(password))) {
    return res.json({
      _id: user._id, name: user.name, email: user.email,
      avatar: user.avatar, isAdmin: user.isAdmin, token: generateToken(user._id),
    });
  }
  return res.status(401).json({ message: 'Invalid email or password' });
};

const getUserProfile = async (req, res) => {
  const user = await User.findById(req.user._id);
  if (user) return res.json(user);
  return res.status(404).json({ message: 'User not found' });
};

const updateUserProfile = async (req, res) => {
  const user = await User.findById(req.user._id);
  if (!user) return res.status(404).json({ message: 'User not found' });
  user.name = req.body.name || user.name;
  user.email = req.body.email || user.email;
  user.phone = req.body.phone || user.phone;
  user.address = req.body.address || user.address;
  if (req.body.password) user.password = req.body.password;
  const updated = await user.save();
  return res.json({
    _id: updated._id, name: updated.name, email: updated.email,
    avatar: updated.avatar, isAdmin: updated.isAdmin, token: generateToken(updated._id),
  });
};

const getUsers = async (req, res) => {
  const users = await User.find({});
  res.json(users);
};

const deleteUser = async (req, res) => {
  const user = await User.findById(req.params.id);
  if (user) { await user.deleteOne(); return res.json({ message: 'User removed' }); }
  return res.status(404).json({ message: 'User not found' });
};

const getUserById = async (req, res) => {
  const user = await User.findById(req.params.id).select('-password');
  if (user) return res.json(user);
  return res.status(404).json({ message: 'User not found' });
};

module.exports = {
  registerUser, authUser, getUserProfile, updateUserProfile,
  getUsers, deleteUser, getUserById,
};
