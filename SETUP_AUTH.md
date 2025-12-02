# Authentication Setup Guide

## 1. Install Required Packages

Run this command to install all authentication dependencies:

```bash
pip install Flask-Login pymongo bcrypt
```

## 2. Install and Start MongoDB

### Option A: MongoDB Community Edition (Local)
1. Download MongoDB from: https://www.mongodb.com/try/download/community
2. Install MongoDB
3. Start MongoDB service:
   ```bash
   # Windows
   net start MongoDB
   
   # Or run manually
   mongod
   ```

### Option B: MongoDB Atlas (Cloud - Recommended)
1. Create free account at: https://www.mongodb.com/cloud/atlas
2. Create a free cluster
3. Get your connection string
4. Update the MONGO_URI in app.py or set environment variable:
   ```bash
   set MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/
   ```

## 3. Run the Application

```bash
python app.py
```

## 4. Access the Application

1. Open browser and go to: http://localhost:5000/login-page
2. Create a new account (Sign Up)
3. Login with your credentials
4. You'll be redirected to the main academic assistant page

## Features

✅ **Secure Authentication**
- Password hashing with bcrypt
- Session management with Flask-Login
- Protected routes (login required)

✅ **User Management**
- User registration with validation
- Email uniqueness check
- Secure password storage

✅ **MongoDB Integration**
- User data stored in MongoDB
- Automatic database creation
- Scalable cloud or local storage

## Database Structure

**Collection: users**
```json
{
  "_id": ObjectId,
  "name": "User Name",
  "email": "user@example.com",
  "password": "hashed_password",
  "created_at": ISODate
}
```

## Environment Variables (Optional)

Create a `.env` file:
```
SECRET_KEY=your-super-secret-key-here
MONGO_URI=mongodb://localhost:27017/
```

## Troubleshooting

**MongoDB Connection Error:**
- Make sure MongoDB is running
- Check connection string is correct
- For Atlas, whitelist your IP address

**Import Errors:**
- Run: `pip install -r requirements.txt`

**Login Not Working:**
- Clear browser cookies
- Check MongoDB is connected
- Check console for error messages
