const express = require('express');
const bodyParser = require('body-parser');
const dotenv = require('dotenv');
const { Permit } = require('permitio');

dotenv.config();

const app = express();
const port = 8000;

app.use(bodyParser.json());

const permit = new Permit({
  token: process.env.PERMIT_API_KEY,
  pdp: process.env.PDP_URL,
});

app.get('/', (req, res) => {
  res.json({ message: 'Hello, Express with Permit!' });
});

// Register a new user
app.post('/register', async (req, res) => {
  const { email, first_name, last_name } = req.body;

  if (!email || !first_name || !last_name) {
    return res.status(400).json({ error: 'Missing required fields' });
  }

  try {
    // Sync user with Permit
    const user = await permit.api.users.sync({
      key: email,
      email,
      first_name,
      last_name,
    });

    // Assign role as part of registration
    const assignedRole = {
      user: email,
      role: 'Reader',
      tenant: 'default'
    };
    const response = await permit.api.assignRole(JSON.stringify(assignedRole));

    // Continue with your app's registration logic
    res.status(201).json({ message: 'User registered and role assigned', user, response });
  } catch (err) {
    console.error('Registration failed:', err);
    res.status(500).json({ error: 'Registration failed' });
  }
});

app.post('/posts', async (req, res) => {
  const { user } = req.body;
  const action = 'create';
  const resource = 'Post';

  if (!user) {
    return res.status(400).json({ error: 'Missing required fields' });
  }

  // Check if the user is allowed to create a post
  try {
    const permitted = await permit.check(user, action, resource);
    if (permitted) {
      // ... proceed with creating the post
      res.json({ message: 'You are authorized to create a post' });
    } else {
      res.status(403).json({ message: 'You are not authorized to create a post' });
    }
  } catch (err) {
    console.error('Error creating post:', err);
    res.status(500).json({ error: 'Error creating post' });
  }
});

app.listen(port, () => {
  console.log(`Server running at http://localhost:${port}`);
});