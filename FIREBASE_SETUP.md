# Enabling Live Firebase Authentication in ClarityFlow

ClarityFlow already includes the Firebase v10 Auth SDK (`firebase-app-compat` + `firebase-auth-compat`) wired into **Sign Up**, **Sign In**, **Continue with Google** (`signInWithPopup`), **Forgot Password** (`sendPasswordResetEmail`), and **Sign Out**.

## 3-Step Setup
1. Open [Firebase Console](https://console.firebase.google.com/), create or select a project, and go to **Authentication -> Sign-in method**.
   - Enable **Email/Password**.
   - Enable **Google** (select a support email and click Save).
   - Under **Authentication -> Settings -> Authorized domains**, add your deployed domain (e.g. `your-app.vercel.app`, `your-app.netlify.app`, or `localhost`).
2. Go to **Project Settings -> Your apps -> Add Web App (`</>`)** and copy your `firebaseConfig` object.
3. Open `frontend/index.html`, search for `CLARITYFLOW_FIREBASE_CONFIG`, and paste your values:

```js
window.CLARITYFLOW_FIREBASE_CONFIG = {
  apiKey: "YOUR_API_KEY",
  authDomain: "YOUR_PROJECT.firebaseapp.com",
  projectId: "YOUR_PROJECT_ID",
  storageBucket: "YOUR_PROJECT.appspot.com",
  messagingSenderId: "YOUR_SENDER_ID",
  appId: "YOUR_APP_ID"
};
```

Once saved, ClarityFlow automatically switches from local preview mode to live Firebase Authentication while keeping the Demo Account (`judge@clarityflow.demo` / `ClarityFlow@2026`) active for hackathon judges.
