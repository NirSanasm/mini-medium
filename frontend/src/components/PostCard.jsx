/* eslint-disable react/prop-types */
import { Link } from "react-router-dom";
import api from "../api";

export default function PostCard({ post, onDelete }) {
  const handleDelete = async () => {
    if (window.confirm("Are you sure you want to delete this post?")) {
      try {
        await api.delete(`/posts/${post.id}`);
        onDelete(post.id);
      } catch (error) {
        console.error("Error deleting post:", error);
      }
    }
  };

  return (
    <div className="card mb-3 shadow-sm">
      <div className="card-body">
        <h5 className="card-title">
          <Link to={`/posts/${post.id}`}>{post.title}</Link>
        </h5>
        <p className="card-text text-muted small">
          by User {post.author_id} • {new Date(post.created_at).toLocaleString()}
        </p>
        <p className="card-text">{post.content.slice(0, 200)}...</p>
        <Link to={`/update/${post.id}`} className="btn btn-primary btn-sm me-2">
          Edit
        </Link>
        <button onClick={handleDelete} className="btn btn-danger btn-sm">
          Delete
        </button>
      </div>
    </div>
  );
}
