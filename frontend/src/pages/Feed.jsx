import { useEffect, useState } from "react";
import api from "../api";
import PostCard from "../components/PostCard";

export default function Feed() {
  const [posts, setPosts] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get("/posts/")
      .then((res) => setPosts(res.data))
      .catch((err) => console.error(err))
      .finally(() => setLoading(false));
  }, []);

  const handleDeletePost = (deletedPostId) => {
    setPosts(posts.filter((post) => post.id !== deletedPostId));
  };

  if (loading) return <p>Loading feed...</p>;

  return (
    <div className="container py-4">
      <h2 className="mb-4">Latest Posts</h2>
      {posts.length === 0 ? (
        <p>No posts yet.</p>
      ) : (
        posts.map((p) => <PostCard key={p.id} post={p} onDelete={handleDeletePost} />)
      )}
    </div>
  );
}
