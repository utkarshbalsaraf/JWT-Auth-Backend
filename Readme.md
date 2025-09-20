# JWT Auth Backend

This project provides a backend implementation for user authentication using JSON Web Tokens (JWT). It is designed to securely manage user registration, login, and protected routes.

## Features

- User registration and login
- JWT-based authentication
- Protected API endpoints
- Password hashing

## Technologies Used

- Node.js
- Express.js
- MongoDB (Mongoose)
- JSON Web Token (JWT)
- bcrypt

## Getting Started

1. Clone the repository.
2. Install dependencies: `npm install`
3. Configure environment variables in `.env`.
4. Start the server: `npm start`

## API Endpoints

- `POST /register` - Register a new user
- `POST /login` - Authenticate user and receive JWT
- `GET /protected` - Access protected route (requires JWT)

## License

This project is licensed under the MIT License.