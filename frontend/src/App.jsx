import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Layout from './components/Layout';
import Dashboard from './pages/Dashboard';
import Providers from './pages/Providers';
import Models from './pages/Models';
import Projects from './pages/Projects';
import RoutingPolicies from './pages/RoutingPolicies';
import RequestLogs from './pages/RequestLogs';

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Layout />}>
          <Route index element={<Navigate to="/dashboard" replace />} />
          <Route path="dashboard" element={<Dashboard />} />
          <Route path="providers" element={<Providers />} />
          <Route path="models" element={<Models />} />
          <Route path="projects" element={<Projects />} />
          <Route path="routing" element={<RoutingPolicies />} />
          <Route path="logs" element={<RequestLogs />} />
        </Route>
      </Routes>
    </Router>
  );
}

export default App;
