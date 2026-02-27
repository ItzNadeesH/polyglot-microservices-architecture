# 🧩 Microservices Lab – Build · Dockerize · Deploy · Test

> SE4010 – Current Trends in Software Engineering  
> Faculty of Computing  
> Semester 2 – 2026

---

## 📌 Project Overview

This project implements a complete **Microservices Architecture** consisting of four independent components:

- 🛍 **Item Service** – Manages product items
- 📦 **Order Service** – Handles customer orders
- 💳 **Payment Service** – Processes payments
- 🚪 **API Gateway** – Single entry point to the system

All services are:

- ✅ Independently developed
- ✅ Containerized using Docker
- ✅ Orchestrated using Docker Compose
- ✅ Accessible via API Gateway

---

# 🏗 System Architecture

```
Client (Postman / Browser)
        ↓
API Gateway :8080
   ├── /items    → Item Service (8081)
   ├── /orders   → Order Service (8082)
   └── /payments → Payment Service (8083)
```

🔹 Services do NOT communicate directly  
🔹 All requests must go through the API Gateway

---

# 🛠 Technology Stack

| Component        | Technology Used |
| ---------------- | --------------- |
| Item Service     | Spring Boot     |
| Order Service    | Node Js         |
| Payment Service  | Fast API        |
| API Gateway      | NGINX           |
| Containerization | Docker          |
| Orchestration    | Docker Compose  |
| Testing          | Postman         |

---

# 🌐 Base URL

All API requests must be sent to:

```
http://localhost:8080
```

---

# 🛍 Item Service API

Base Path: `/items`

---

## 🔹 Get All Items

**Request**

```
GET /items
```

**Example**

```bash
curl http://localhost:8080/items
```

**Response**

```json
["Book", "Laptop", "Phone"]
```

---

## 🔹 Add New Item

**Request**

```
POST /items
```

**Body**

```json
{
  "name": "Headphones"
}
```

**Response**

```json
"Item added: Headphones"
```

---

## 🔹 Get Item by ID

```
GET /items/{id}
```

**Example**

```bash
curl http://localhost:8080/items/1
```

**Response**

```json
"Laptop"
```

---

# 📦 Order Service API

Base Path: `/orders`

---

## 🔹 Get All Orders

```
GET /orders
```

**Response**

```json
[
  {
    "id": 1,
    "item": "Laptop",
    "quantity": 2,
    "customerId": "C001",
    "status": "PENDING"
  }
]
```

---

## 🔹 Place New Order

```
POST /orders
```

**Body**

```json
{
  "item": "Laptop",
  "quantity": 2,
  "customerId": "C001"
}
```

**Response**

```json
{
  "id": 1,
  "item": "Laptop",
  "quantity": 2,
  "customerId": "C001",
  "status": "PENDING"
}
```

---

## 🔹 Get Order by ID

```
GET /orders/{id}
```

**Example**

```bash
curl http://localhost:8080/orders/1
```

---

# 💳 Payment Service API

Base Path: `/payments`

---

## 🔹 Get All Payments

```
GET /payments
```

---

## 🔹 Process Payment

```
POST /payments/process
```

**Body**

```json
{
  "orderId": 1,
  "amount": 1299.99,
  "method": "CARD"
}
```

**Response**

```json
{
  "id": 1,
  "orderId": 1,
  "amount": 1299.99,
  "method": "CARD",
  "status": "SUCCESS"
}
```

---

## 🔹 Get Payment by ID

```
GET /payments/{id}
```

---

# 🐳 Docker Setup

## 🔹 Build All Services

```bash
docker-compose build
```

## 🔹 Start Services

```bash
docker-compose up
```

## 🔹 Run in Background

```bash
docker-compose up -d
```

## 🔹 View Running Containers

```bash
docker ps
```

## 🔹 Stop Services

```bash
docker-compose down
```

---

# 📂 Project Structure

```
microservices-lab/
│
├── item-service/
│   └── Dockerfile
│
├── order-service/
│   └── Dockerfile
│
├── payment-service/
│   └── Dockerfile
│
├── nginx.conf
└── docker-compose.yml
```

---

# 🧪 Testing Instructions

1. Start all services using Docker Compose
2. Open Postman
3. Create a collection named **Microservices Lab**
4. Test all endpoints using:

```
http://localhost:8080
```

✔ Verify GET endpoints  
✔ Verify POST endpoints  
✔ Check proper status codes

---

# 🎯 Learning Outcomes Achieved

- ✔ Implemented RESTful microservices
- ✔ Configured API Gateway routing
- ✔ Containerized services using Docker
- ✔ Used Docker Compose for orchestration
- ✔ Tested multi-service system using Postman
- ✔ Applied Microservices Architecture principles

---

# 🚀 Future Improvements

- Add persistent database (MySQL / PostgreSQL)
- Add service-to-service communication
- Implement authentication (JWT)
- Add centralized logging
- Add Swagger/OpenAPI documentation

---

# 📜 License

This project was developed for academic purposes under  
SE4010 – Current Trends in Software Engineering.

---
