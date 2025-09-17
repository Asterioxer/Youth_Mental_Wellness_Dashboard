import { Card, CardContent } from "../ui/card"
import { Button } from "../ui/button"
import { Calendar, BookOpen, Heart, Brain, Plus, Zap } from "lucide-react"

const quickActions = [
  {
    title: "Daily Check-in",
    description: "How are you feeling today?",
    icon: Calendar,
    color: "from-blue-500 to-cyan-500",
    bgColor: "from-blue-50 to-cyan-50",
    borderColor: "border-blue-200/50",
    action: "Start Check-in",
    time: "2 min",
  },
  {
    title: "Write in Journal",
    description: "Express your thoughts",
    icon: BookOpen,
    color: "from-green-500 to-emerald-500", 
    bgColor: "from-green-50 to-emerald-50",
    borderColor: "border-green-200/50",
    action: "Start Writing",
    time: "5 min",
  },
  {
    title: "Track Mood",
    description: "Log your emotions",
    icon: Heart,
    color: "from-pink-500 to-rose-500",
    bgColor: "from-pink-50 to-rose-50", 
    borderColor: "border-pink-200/50",
    action: "Log Mood",
    time: "1 min",
  },
  {
    title: "AI Chat",
    description: "Get personalized support",
    icon: Brain,
    color: "from-violet-500 to-purple-500",
    bgColor: "from-violet-50 to-purple-50",
    borderColor: "border-violet-200/50",
    action: "Start Chat",
    time: "Anytime",
  },
]

export function QuickActions() {
  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-xl font-bold text-gray-900">Quick Actions</h2>
          <p className="text-gray-600">Choose what feels right for you today</p>
        </div>
        <Button variant="outline" size="sm" className="gap-2">
          <Plus className="w-4 h-4" />
          Custom
        </Button>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {quickActions.map((action, index) => (
          <Card 
            key={index}
            className={`bg-gradient-to-br ${action.bgColor} ${action.borderColor} hover:shadow-xl hover:scale-[1.02] transition-all duration-300 cursor-pointer group`}
          >
            <CardContent className="p-6">
              <div className="flex items-start justify-between mb-4">
                <div className={`w-12 h-12 bg-gradient-to-r ${action.color} rounded-xl flex items-center justify-center shadow-lg group-hover:scale-110 transition-transform`}>
                  <action.icon className="w-6 h-6 text-white" />
                </div>
                <div className="text-right">
                  <div className="flex items-center gap-1 text-xs text-gray-500">
                    <Zap className="w-3 h-3" />
                    {action.time}
                  </div>
                </div>
              </div>
              
              <div className="space-y-2 mb-4">
                <h3 className="font-semibold text-gray-900">{action.title}</h3>
                <p className="text-sm text-gray-600">{action.description}</p>
              </div>

              <Button 
                className={`w-full bg-gradient-to-r ${action.color} hover:opacity-90 text-white border-0 shadow-lg`}
                size="sm"
              >
                {action.action}
              </Button>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  )
}