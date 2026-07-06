import React, { useState } from 'react';
import './App.css';
import Dashboard from './components/Dashboard';
import AlertsView from './components/AlertsView';
import InvestigationsView from './components/InvestigationsView';
import ChartsView from './components/ChartsView';
import ResponseLog from './components/ResponseLog';

function App() {
  const [currentView, setCurrentView] = useState('dashboard');

  return (
    <div className="app">
      <header className="app-header">
        <div className="header-content">
          <h1>Shield Identity Threat Detection Response</h1>
          <p>Real-time threat monitoring and automated response system</p>
        </div>
        <div className="status-indicator">
          <span className="status-dot online"></span>
          System Online
        </div>
      </header>

      <nav className="app-nav">
        <button 
          className={currentView === 'dashboard' ? 'nav-btn active' : 'nav-btn'}
          onClick={() => setCurrentView('dashboard')}
        >
          Dashboard
        </button>
        <button 
          className={currentView === 'alerts' ? 'nav-btn active' : 'nav-btn'}
          onClick={() => setCurrentView('alerts')}
        >
          Alerts
        </button>
        <button 
          className={currentView === 'investigations' ? 'nav-btn active' : 'nav-btn'}
          onClick={() => setCurrentView('investigations')}
        >
          Investigations
        </button>
        <button 
          className={currentView === 'charts' ? 'nav-btn active' : 'nav-btn'}
          onClick={() => setCurrentView('charts')}
        >
          Charts & Trends
        </button>
        <button 
          className={currentView === 'responses' ? 'nav-btn active' : 'nav-btn'}
          onClick={() => setCurrentView('responses')}
        >
          Responses
        </button>
      </nav>

      <main className="app-main">
        {currentView === 'dashboard' && <Dashboard />}
        {currentView === 'alerts' && <AlertsView />}
        {currentView === 'investigations' && <InvestigationsView />}
        {currentView === 'charts' && <ChartsView />}
        {currentView === 'responses' && <ResponseLog />}
      </main>

      <footer className="app-footer">
        <p>Identity Threat Detection System v1.0.0 | API: http://localhost:8000/docs</p>
      </footer>
    </div>
  );
}

export default App;
