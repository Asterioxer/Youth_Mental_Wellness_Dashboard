import { Calendar, Target, TrendingUp, Award } from "lucide-react"
import { Card, CardContent } from "../ui/card"
import { Progress } from "../ui/progress"

export function HeroSection() {
  const currentHour = new Date().getHours()
  const getGreeting = () => {
    if (currentHour < 12) return "Good morning"
    if (currentHour < 17) return "Good afternoon"  
    if (currentHour < 20) return "Good evening"
    return "Good night"
  }

  const todayProgress = 75 // Example progress
  const streakDays = 7
  const weeklyGoal = 5
  const completedDays = 4

  return (
    <div className="mb-8">
      {/* Welcome Message */}
      <div className="text-center mb-6">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">
          {getGreeting()}, <span className="bg-gradient-to-r from-violet-600 to-blue-600 bg-clip-text text-transparent">John</span>! ✨
        </h1>
        <p className="text-gray-600 text-lg">Ready to nurture your mind today?</p>
      </div>

      {/* Stats Cards */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4 mb-6">
        <Card className="bg-gradient-to-br from-orange-50 to-red-50 border-orange-200/50 hover:shadow-lg transition-all duration-300">
          <CardContent className="p-4">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 bg-gradient-to-r from-orange-400 to-red-500 rounded-full flex items-center justify-center">
                <Award className="w-5 h-5 text-white" />
              </div>
              <div>
                <p className="text-2xl font-bold text-gray-900">{streakDays}</p>
                <p className="text-xs text-gray-600">Day Streak 🔥</p>
              </div>
            </div>
          </CardContent>
        </Card>

        <Card className="bg-gradient-to-br from-green-50 to-emerald-50 border-green-200/50 hover:shadow-lg transition-all duration-300">
          <CardContent className="p-4">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 bg-gradient-to-r from-green-400 to-emerald-500 rounded-full flex items-center justify-center">
                <Target className="w-5 h-5 text-white" />
              </div>
              <div>
                <p className="text-2xl font-bold text-gray-900">{completedDays}/{weeklyGoal}</p>
                <p className="text-xs text-gray-600">Weekly Goal</p>
              </div>
            </div>
          </CardContent>
        </Card>

        <Card className="bg-gradient-to-br from-blue-50 to-cyan-50 border-blue-200/50 hover:shadow-lg transition-all duration-300">
          <CardContent className="p-4">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 bg-gradient-to-r from-blue-400 to-cyan-500 rounded-full flex items-center justify-center">
                <TrendingUp className="w-5 h-5 text-white" />
              </div>
              <div>
                <p className="text-2xl font-bold text-gray-900">4.2</p>
                <p className="text-xs text-gray-600">Avg Mood</p>
              </div>
            </div>
          </CardContent>
        </Card>

        <Card className="bg-gradient-to-br from-purple-50 to-violet-50 border-purple-200/50 hover:shadow-lg transition-all duration-300">
          <CardContent className="p-4">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 bg-gradient-to-r from-purple-400 to-violet-500 rounded-full flex items-center justify-center">
                <Calendar className="w-5 h-5 text-white" />
              </div>
              <div>
                <p className="text-2xl font-bold text-gray-900">42</p>
                <p className="text-xs text-gray-600">Entries</p>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Today's Progress */}
      <Card className="bg-gradient-to-r from-violet-500/10 via-purple-500/10 to-blue-500/10 border-violet-200/50">
        <CardContent className="p-6">
          <div className="flex items-center justify-between mb-4">
            <div>
              <h3 className="font-semibold text-gray-900">Today's Progress</h3>
              <p className="text-sm text-gray-600">Keep going, you're doing great!</p>
            </div>
            <div className="text-right">
              <p className="text-2xl font-bold text-violet-600">{todayProgress}%</p>
              <p className="text-xs text-gray-600">Complete</p>
            </div>
          </div>
          <Progress value={todayProgress} className="h-3 bg-white/50" />
          <div className="flex justify-between mt-2 text-xs text-gray-600">
            <span>Check-in ✓</span>
            <span>Journal ✓</span>
            <span>Mood ✓</span>
            <span>Reflection</span>
          </div>
        </CardContent>
      </Card>
    </div>
  )
}