const express = require("express");
const app = express();
const port = 8082;

const orderRoutes = require("./order-controller");

app.use(express.json());

app.use("/orders", orderRoutes);

app.listen(port, "0.0.0.0", () => {
  console.log(`Order service listening on port ${port}`);
});
