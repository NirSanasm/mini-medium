
import { Routes, Route, Link } from "react-router-dom";
import Feed from "./pages/Feed";
import Signup from "./pages/SignUp";
import Login from "./pages/Login";
import CreatePost from "./components/CreatePost";
import UpdatePost from "./pages/UpdatePost";
import PostDetails from "./pages/PostDetails";
import { useAuth } from "./AuthContext";

export default function App() {
  const { token, logout } = useAuth();

  return (
    <div>
      <nav className="navbar navbar-expand navbar-light bg-light">
        <div className="container">
          <Link className="navbar-brand" to="/">Mini-Medium</Link>
          <div>
            {token ? (
              <>
                <Link className="btn btn-primary btn-sm me-2" to="/create">Create Post</Link>
                <button className="btn btn-outline-danger btn-sm" onClick={logout}>
                  Logout
                </button>
              </>
            ) : (
              <>
                <Link className="btn btn-outline-primary btn-sm me-2" to="/login">Login</Link>
                <Link className="btn btn-primary btn-sm" to="/signup">Sign Up</Link>
              </>
            )}
          </div>
        </div>
      </nav>

      <Routes>
        <Route path="/" element={<Feed />} />
        <Route path="/signup" element={<Signup />} />
        <Route path="/login" element={<Login />} />
        <Route path="/create" element={<CreatePost />} />
        <Route path="/update/:postId" element={<UpdatePost />} />
        <Route path="/posts/:postId" element={<PostDetails />} />
      </Routes>
    </div>
  );
}
