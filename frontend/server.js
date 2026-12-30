
const express = require('express');
const path = require('path');

const app = express();
const PORT = 3000;
const BACKEND_URL = process.env.BACKEND_URL || 'http://127.0.0.1:5000';

app.use(express.urlencoded({ extended: true }));
app.use(express.static(path.join(__dirname, 'public')));

// Forward form data to Flask backend
app.post('/submit', async (req, res) => {
    try {
        const response = await fetch(
            `${BACKEND_URL}/submittodoitem`,
            {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(req.body)
            }
        );

        const result = await response.json();

        if (!response.ok) {
            return res.status(response.status).send(result.error);
        }

        res.send(result.message);

    } catch (error) {
        console.error(error);
        res.status(500).send('Unable to connect to Flask backend');
    }
});

app.listen(PORT, () => {
    console.log(`Frontend running at http://localhost:${PORT}`);
});
