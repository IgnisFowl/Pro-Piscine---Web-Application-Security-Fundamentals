const express = require('express');
const bodyParser = require('body-parser');
const path = require('path');
const cookieParser = require('cookie-parser');
const csrf = require('csurf');

const app = express();

// By default, the port 8080 will be used if the APP_PORT environment variable is not set
const PORT = process.env.APP_PORT || 8080;

// Simple in-memory "bank" balance (for demo only)
let balance = 1000;

// Set up middleware
app.use(cookieParser());
app.use(bodyParser.urlencoded({ extended: true }));
app.use(bodyParser.json());

// Enable CSRF protection
const csrfProtection = csrf({ cookie: true });
app.use(csrfProtection);

// Serve static files (if needed)
app.use(express.static(__dirname));

// Route to serve HTML
app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'index.html'));
});

// Endpoint to return balance
app.get('/balance', (req, res) => {
    res.json({ balance });
});

// Endpoint to get CSRF token (for AJAX/front-end usage)
app.get('/csrf-token', (req, res) => {
    res.json({ csrfToken: req.csrfToken() });
});

// Transfer money with CSRF protection
app.post('/transfer', (req, res) => {
    const amount = parseInt(req.body.amount);
    if (!isNaN(amount) && amount > 0 && amount <= balance) {
        balance -= amount;
        res.json({ success: true });
    } else {
        res.json({ success: false, error: 'Invalid transfer amount or insufficient balance.' });
    }
});

// Handle CSRF errors gracefully
app.use((err, req, res, next) => {
    if (err.code !== 'EBADCSRFTOKEN') return next(err);
    res.status(403).json({ error: 'Invalid CSRF token.' });
});

app.listen(PORT, () => {
    console.log(`Server running on http://localhost:${PORT}`);
});
