import React, { useState } from 'react';
import { NavLink, useNavigate } from 'react-router-dom';
import { motion, AnimatePresence } from 'framer-motion';
import {
  LayoutDashboard,
  Boxes,
  ShoppingCart,
  TrendingUp,
  FileBarChart,
  Receipt,
  Settings,
  ChevronLeft,
  ChevronRight,
  LogOut,
  ShieldCheck,
  X,
} from 'lucide-react';
import { useAuth } from '../../context/AuthContext';

interface SidebarProps {
  collapsed?: boolean;
  onToggle?: () => void;
  mobileOpen?: boolean;
  onCloseMobile?: () => void;
}

const navItems = [
  { name: 'Dashboard', path: '/', icon: LayoutDashboard },
  { name: 'Stock Management', path: '/stock', icon: Boxes },
  { name: 'Sales Management', path: '/sales', icon: ShoppingCart },
  { name: 'Profit & Revenue', path: '/profit-revenue', icon: TrendingUp },
  { name: 'Reports & Analytics', path: '/reports', icon: FileBarChart },
  { name: 'Expenses', path: '/expenses', icon: Receipt },
  { name: 'Settings', path: '/settings', icon: Settings },
];

export const Sidebar: React.FC<SidebarProps> = ({
  mobileOpen = false,
  onCloseMobile,
}) => {
  const [isCollapsed, setIsCollapsed] = useState(false);
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    onCloseMobile?.();
    navigate('/login');
  };

  const renderNavLinks = (isMobile = false) => (
    <nav className="flex-1 overflow-y-auto px-3 py-4 space-y-1.5">
      {navItems.map((item) => {
        const Icon = item.icon;
        return (
          <NavLink
            key={item.path}
            to={item.path}
            end={item.path === '/'}
            onClick={() => isMobile && onCloseMobile?.()}
            className={({ isActive }) =>
              `group relative flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all duration-150 ${
                isActive
                  ? 'bg-blue-600 text-white shadow-md shadow-blue-600/25'
                  : 'text-slate-400 hover:text-slate-100 hover:bg-slate-800/60'
              }`
            }
          >
            {({ isActive }) => (
              <>
                <Icon
                  className={`w-5 h-5 shrink-0 transition-transform duration-200 group-hover:scale-110 ${
                    isActive ? 'text-white' : 'text-slate-400 group-hover:text-slate-200'
                  }`}
                />
                {(isMobile || !isCollapsed) && (
                  <span className="whitespace-nowrap">{item.name}</span>
                )}
                {isActive && (isMobile || !isCollapsed) && (
                  <div className="absolute right-2 w-1.5 h-4 bg-white/70 rounded-full" />
                )}
              </>
            )}
          </NavLink>
        );
      })}
    </nav>
  );

  const renderUserFooter = (isMobile = false) => (
    <div className="p-3 border-t border-slate-800/80 bg-slate-900/40">
      <div className="flex items-center gap-3 p-2 rounded-xl hover:bg-slate-800/50 transition-colors">
        <img
          src={
            user?.avatar_url ||
            'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=100&auto=format&fit=crop&q=80'
          }
          alt="Avatar"
          className="w-9 h-9 rounded-full object-cover ring-2 ring-blue-500/30 shrink-0"
        />
        {(isMobile || !isCollapsed) && (
          <div className="flex-1 min-w-0">
            <p className="text-xs font-semibold text-white truncate flex items-center gap-1">
              {user?.full_name || 'Store Admin'}
              <ShieldCheck className="w-3.5 h-3.5 text-blue-400 inline shrink-0" />
            </p>
            <p className="text-[11px] text-slate-400 truncate capitalize">
              {user?.role || 'Manager'}
            </p>
          </div>
        )}

        <button
          onClick={handleLogout}
          title="Log Out"
          className="p-1.5 rounded-lg text-slate-400 hover:text-rose-400 hover:bg-rose-500/10 transition-colors ml-auto"
        >
          <LogOut className="w-4 h-4" />
        </button>
      </div>
    </div>
  );

  return (
    <>
      {/* Desktop Sidebar */}
      <motion.aside
        initial={false}
        animate={{ width: isCollapsed ? 80 : 260 }}
        transition={{ duration: 0.25, ease: 'easeInOut' }}
        className="hidden md:flex relative flex-col h-screen bg-[#0F172A] text-slate-300 border-r border-slate-800 select-none z-30 shrink-0"
      >
        {/* Brand Header */}
        <div className="h-18 flex items-center justify-between px-4 border-b border-slate-800/80">
          <div className="flex items-center gap-3 overflow-hidden">
            <div className="w-10 h-10 rounded-xl bg-black/80 border border-amber-500/40 overflow-hidden flex items-center justify-center shrink-0 p-0.5 shadow-md">
              <img src="/logo.png" alt="House of DNA Logo" className="w-full h-full object-contain" />
            </div>
            <AnimatePresence>
              {!isCollapsed && (
                <motion.div
                  initial={{ opacity: 0, x: -10 }}
                  animate={{ opacity: 1, x: 0 }}
                  exit={{ opacity: 0, x: -10 }}
                  transition={{ duration: 0.15 }}
                  className="flex flex-col whitespace-nowrap"
                >
                  <span className="font-bold text-white text-base tracking-tight flex items-center gap-1.5">
                    House of DNA
                    <span className="text-[10px] uppercase font-semibold tracking-wider px-1.5 py-0.5 rounded bg-amber-500/20 text-amber-400 border border-amber-500/30">
                      Retail
                    </span>
                  </span>
                  <span className="text-[11px] text-amber-200/80 italic font-serif">
                    Style runs in your DNA
                  </span>
                </motion.div>
              )}
            </AnimatePresence>
          </div>

          {/* Toggle Collapse Button */}
          <button
            onClick={() => setIsCollapsed(!isCollapsed)}
            className="p-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800 transition-colors"
            title={isCollapsed ? 'Expand Sidebar' : 'Collapse Sidebar'}
          >
            {isCollapsed ? <ChevronRight className="w-4 h-4" /> : <ChevronLeft className="w-4 h-4" />}
          </button>
        </div>

        {renderNavLinks(false)}
        {renderUserFooter(false)}
      </motion.aside>

      {/* Mobile Drawer Sidebar */}
      <AnimatePresence>
        {mobileOpen && (
          <div className="fixed inset-0 z-50 md:hidden flex">
            {/* Backdrop */}
            <motion.div
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              onClick={onCloseMobile}
              className="fixed inset-0 bg-slate-900/60 backdrop-blur-xs"
            />

            {/* Drawer Panel */}
            <motion.aside
              initial={{ x: -280 }}
              animate={{ x: 0 }}
              exit={{ x: -280 }}
              transition={{ duration: 0.2, ease: 'easeOut' }}
              className="relative flex flex-col w-72 max-w-[85vw] h-full bg-[#0F172A] text-slate-300 border-r border-slate-800 select-none z-10 shadow-2xl"
            >
              <div className="h-18 flex items-center justify-between px-4 border-b border-slate-800/80">
                <div className="flex items-center gap-3 overflow-hidden">
                  <div className="w-10 h-10 rounded-xl bg-black/80 border border-amber-500/40 overflow-hidden flex items-center justify-center shrink-0 p-0.5 shadow-md">
                    <img src="/logo.png" alt="House of DNA Logo" className="w-full h-full object-contain" />
                  </div>
                  <div className="flex flex-col whitespace-nowrap">
                    <span className="font-bold text-white text-base tracking-tight flex items-center gap-1.5">
                      House of DNA
                    </span>
                    <span className="text-[11px] text-amber-200/80 italic font-serif">
                      Style runs in your DNA
                    </span>
                  </div>
                </div>
                <button
                  onClick={onCloseMobile}
                  className="p-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800 transition-colors"
                  title="Close Menu"
                >
                  <X className="w-5 h-5" />
                </button>
              </div>

              {renderNavLinks(true)}
              {renderUserFooter(true)}
            </motion.aside>
          </div>
        )}
      </AnimatePresence>
    </>
  );
};
