import { Calendar, MessageCircle, BookOpen, Heart, BarChart3, Settings, User, Home, Brain, Sparkles } from "lucide-react"
import { Sidebar, SidebarContent, SidebarGroup, SidebarGroupContent, SidebarGroupLabel, SidebarMenu, SidebarMenuButton, SidebarMenuItem, SidebarHeader, SidebarFooter } from "../ui/sidebar"
import { Avatar, AvatarFallback, AvatarImage } from "../ui/avatar"
import { Badge } from "../ui/badge"

const navigation = [
  {
    title: "Home",
    icon: Home,
    url: "/dashboard",
    isActive: true,
    badge: null,
  },
  {
    title: "Daily Check-in",
    icon: Calendar,
    url: "/checkin",
    isActive: false,
    badge: "New",
  },
  {
    title: "Journal",
    icon: BookOpen,
    url: "/journal",
    isActive: false,
    badge: null,
  },
  {
    title: "Mood Tracker",
    icon: Heart,
    url: "/mood",
    isActive: false,
    badge: null,
  },
  {
    title: "AI Companion",
    icon: Brain,
    url: "/chat",
    isActive: false,
    badge: "✨",
  },
  {
    title: "Insights",
    icon: BarChart3,
    url: "/analytics",
    isActive: false,
    badge: null,
  },
]

const bottomNavigation = [
  {
    title: "Profile",
    icon: User,
    url: "/profile",
  },
  {
    title: "Settings",
    icon: Settings,
    url: "/settings",
  },
]

export function DashboardSidebar() {
  return (
    <Sidebar className="border-r border-sidebar-border">
      <SidebarHeader className="p-6">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 bg-gradient-to-br from-violet-500 via-purple-500 to-blue-500 rounded-xl flex items-center justify-center shadow-lg">
            <Sparkles className="w-5 h-5 text-white" />
          </div>
          <div>
            <h1 className="text-xl font-bold text-sidebar-foreground bg-gradient-to-r from-violet-600 to-blue-600 bg-clip-text text-transparent">MindBloom</h1>
            <p className="text-xs text-sidebar-foreground/60 -mt-1">Your wellness journey</p>
          </div>
        </div>
      </SidebarHeader>

      <SidebarContent>
        <SidebarGroup>
          <SidebarGroupLabel className="text-sidebar-foreground/60 px-6">Main</SidebarGroupLabel>
          <SidebarGroupContent>
            <SidebarMenu>
              {navigation.map((item) => (
                <SidebarMenuItem key={item.title}>
                  <SidebarMenuButton 
                    asChild 
                    isActive={item.isActive}
                    className="mx-2 rounded-xl"
                  >
                    <a href={item.url} className="flex items-center justify-between px-4 py-3 group">
                      <div className="flex items-center gap-3">
                        <item.icon className="w-4 h-4" />
                        <span>{item.title}</span>
                      </div>
                      {item.badge && (
                        <Badge variant="secondary" className="text-xs px-2 py-0.5 bg-gradient-to-r from-violet-100 to-blue-100 text-violet-700 border-0">
                          {item.badge}
                        </Badge>
                      )}
                    </a>
                  </SidebarMenuButton>
                </SidebarMenuItem>
              ))}
            </SidebarMenu>
          </SidebarGroupContent>
        </SidebarGroup>
      </SidebarContent>

      <SidebarFooter className="p-6">
        <SidebarMenu>
          {bottomNavigation.map((item) => (
            <SidebarMenuItem key={item.title}>
              <SidebarMenuButton asChild className="rounded-lg">
                <a href={item.url} className="flex items-center gap-3 px-4 py-2">
                  <item.icon className="w-4 h-4" />
                  <span>{item.title}</span>
                </a>
              </SidebarMenuButton>
            </SidebarMenuItem>
          ))}
        </SidebarMenu>
        
        <div className="mt-4 pt-4 border-t border-sidebar-border">
          <div className="flex items-center gap-3 px-2">
            <Avatar className="w-8 h-8">
              <AvatarImage src="/api/placeholder/32/32" />
              <AvatarFallback className="bg-blue-500 text-white">JD</AvatarFallback>
            </Avatar>
            <div className="flex-1 min-w-0">
              <p className="text-sm font-medium text-sidebar-foreground truncate">John Doe</p>
              <p className="text-xs text-sidebar-foreground/60 truncate">Premium Member</p>
            </div>
          </div>
        </div>
      </SidebarFooter>
    </Sidebar>
  )
}