import React from 'react';
import { Users, BookOpen, Clock, AlertTriangle } from 'lucide-react';

const StatCard = ({ title, value, icon: Icon, colorClass }) => (
  <div className="bg-white rounded-xl p-6 shadow-sm flex items-center space-x-4">
    <div className={`p-4 rounded-full ${colorClass} text-white`}>
      <Icon size={24} />
    </div>
    <div>
      <h3 className="text-gray-500 text-sm font-medium">{title}</h3>
      <p className="text-2xl font-bold text-gray-800">{value}</p>
    </div>
  </div>
);

const Dashboard = () => {
  return (
    <div>
      <h1 className="text-3xl font-bold text-gray-800 mb-8">Dashboard</h1>
      
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        <StatCard title="Préstamos Activos" value="124" icon={BookOpen} colorClass="bg-blue-600" />
        <StatCard title="Devoluciones Pendientes" value="38" icon={Clock} colorClass="bg-yellow-500" />
        <StatCard title="Préstamos Vencidos" value="12" icon={AlertTriangle} colorClass="bg-red-500" />
        <StatCard title="Usuarios Registrados" value="845" icon={Users} colorClass="bg-green-500" />
      </div>

      <div className="bg-white rounded-xl shadow-sm p-6">
        <h2 className="text-xl font-bold text-gray-800 mb-4">Préstamos Recientes</h2>
        <div className="overflow-x-auto">
          <table className="w-full text-left">
            <thead>
              <tr className="border-b text-gray-500">
                <th className="py-3 font-medium">Libro</th>
                <th className="py-3 font-medium">Usuario</th>
                <th className="py-3 font-medium">Fecha</th>
                <th className="py-3 font-medium">Estado</th>
              </tr>
            </thead>
            <tbody>
              {[1, 2, 3].map((i) => (
                <tr key={i} className="border-b last:border-0 hover:bg-gray-50">
                  <td className="py-4">El Alquimista</td>
                  <td className="py-4">juan.perez@example.com</td>
                  <td className="py-4">02 Jun 2026</td>
                  <td className="py-4">
                    <span className="px-3 py-1 rounded-full text-xs font-medium bg-blue-100 text-blue-800">
                      Activo
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
