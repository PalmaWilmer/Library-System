import React from 'react';
import { Search } from 'lucide-react';

const Catalog = () => {
  return (
    <div>
      <h1 className="text-3xl font-bold text-gray-800 mb-8">Catálogo de Biblioteca</h1>
      
      <div className="bg-white rounded-xl shadow-sm p-6 mb-8">
        <div className="flex items-center bg-gray-50 border rounded-lg px-4 py-2">
          <Search className="text-gray-400 mr-3" />
          <input 
            type="text" 
            placeholder="Buscar por título, autor, ISBN..." 
            className="w-full bg-transparent outline-none text-gray-700"
          />
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
        {[1, 2, 3, 4, 5, 6].map((i) => (
          <div key={i} className="bg-white rounded-xl shadow-sm overflow-hidden hover:shadow-md transition">
            <div className="h-48 bg-gray-200 flex items-center justify-center">
              <span className="text-gray-400 font-medium">Portada</span>
            </div>
            <div className="p-5">
              <h3 className="font-bold text-lg text-gray-800 mb-1">Cien Años de Soledad</h3>
              <p className="text-gray-500 text-sm mb-3">Gabriel García Márquez</p>
              <div className="flex justify-between items-center">
                <span className="text-xs font-medium px-2 py-1 bg-green-100 text-green-800 rounded">Disponible</span>
                <button className="text-blue-600 text-sm font-medium hover:text-blue-800">Ver Detalles</button>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default Catalog;
