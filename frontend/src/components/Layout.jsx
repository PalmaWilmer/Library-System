import React from 'react';
import { Outlet, Link, useNavigate } from 'react-router-dom';
import { BookOpen, Home, LogOut, Settings } from 'lucide-react';

const Layout = () => {
  const navigate = useNavigate();

  const handleLogout = () => {
    localStorage.removeItem('token');
    navigate('/login');
  };

  return (
    <div className="flex h-screen overflow-hidden bg-gray-100">
      <aside className="w-64 flex flex-col bg-blue-900 text-white">
        <div className="p-4 flex items-center space-x-3 text-2xl font-bold bg-blue-800">
          <BookOpen />
          <span>Library Sys</span>
        </div>
        <nav className="flex-1 px-4 py-6 space-y-2">
          <Link to="/dashboard" className="flex items-center space-x-3 p-3 rounded hover:bg-blue-800 transition">
            <Home size={20} />
            <span>Dashboard</span>
          </Link>
          <Link to="/catalog" className="flex items-center space-x-3 p-3 rounded hover:bg-blue-800 transition">
            <BookOpen size={20} />
            <span>Catálogo</span>
          </Link>
        </nav>
        <div className="p-4">
          <button onClick={handleLogout} className="flex items-center space-x-3 p-3 w-full rounded hover:bg-red-700 transition text-left">
            <LogOut size={20} />
            <span>Cerrar Sesión</span>
          </button>
        </div>
      </aside>
      <main className="flex-1 overflow-y-auto p-8">
        <Outlet />
      </main>
    </div>
  );
};

export default Layout;
