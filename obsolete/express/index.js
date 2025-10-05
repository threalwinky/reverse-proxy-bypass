const express = require('express')

const app = express()

app.get('/', (req, res) => {
    return res.send("Hello world from Express")
})

app.get('/admin', (req, res) => {
    return res.send("You have catched admin from Express")
})

app.listen(3000, '0.0.0.0', () => {
    console.log('Express listen to port 3000')
})