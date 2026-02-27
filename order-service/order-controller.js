const express = require("express");

const router = express.Router();

let orders = [];
let idCounter = 1;

router.get("/", (req, res) => {
  res.json(orders);
});

router.post("/", (req, res) => {
  const order = { ...req.body, id: idCounter++, status: "PENDING" };
  orders.push(order);
  res.status(201).json(order);
});

router.get("/:id", (req, res) => {
  const id = parseInt(req.params.id, 10);
  const order = orders.find((o) => o.id === id);
  if (order) {
    res.json(order);
  } else {
    res.status(404).send({ error: "Order not found" });
  }
});

module.exports = router;
