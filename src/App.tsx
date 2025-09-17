import { SidebarProvider, SidebarInset } from "./components/ui/sidebar"
import { DashboardSidebar } from "./components/dashboard/Sidebar"
import { HeroSection } from "./components/dashboard/HeroSection"
import { QuickActions } from "./components/dashboard/QuickActions"
import { InsightCard } from "./components/dashboard/InsightCard"
import { MotivationalQuote } from "./components/dashboard/MotivationalQuote"

export default function App() {
  return (
    <SidebarProvider>
      <div className="flex h-screen w-full bg-gradient-to-br from-slate-50 via-blue-50/30 to-indigo-50/30">
        <DashboardSidebar />
        <SidebarInset className="flex-1">
          <main className="p-6 h-full overflow-auto">
            {/* Hero Section */}
            <HeroSection />
            
            {/* Main Content Grid */}
            <div className="grid grid-cols-1 xl:grid-cols-3 gap-8">
              {/* Left Column - Quick Actions */}
              <div className="xl:col-span-2">
                <QuickActions />
              </div>
              
              {/* Right Column - Insights & Quote */}
              <div className="space-y-8">
                <InsightCard />
                <MotivationalQuote />
              </div>
            </div>
          </main>
        </SidebarInset>
      </div>
    </SidebarProvider>
  )
}