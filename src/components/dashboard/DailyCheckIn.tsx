import { useState } from "react"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../ui/card"
import { Button } from "../ui/button"
import { CheckCircle2, Circle } from "lucide-react"

const moodOptions = [
  { emoji: "😊", label: "Great", value: 5, color: "text-green-500" },
  { emoji: "🙂", label: "Good", value: 4, color: "text-lime-500" },
  { emoji: "😐", label: "Okay", value: 3, color: "text-yellow-500" },
  { emoji: "🙁", label: "Low", value: 2, color: "text-orange-500" },
  { emoji: "😢", label: "Rough", value: 1, color: "text-red-500" },
]

const checklistItems = [
  "Drank enough water",
  "Got adequate sleep",
  "Spent time outdoors", 
  "Connected with loved ones",
  "Practiced gratitude",
]

export function DailyCheckIn() {
  const [selectedMood, setSelectedMood] = useState<number | null>(null)
  const [checkedItems, setCheckedItems] = useState<Set<number>>(new Set())
  const [isCompleted, setIsCompleted] = useState(false)

  const toggleChecklistItem = (index: number) => {
    const newChecked = new Set(checkedItems)
    if (newChecked.has(index)) {
      newChecked.delete(index)
    } else {
      newChecked.add(index)
    }
    setCheckedItems(newChecked)
  }

  const handleComplete = () => {
    if (selectedMood !== null) {
      setIsCompleted(true)
    }
  }

  if (isCompleted) {
    return (
      <Card className="bg-gradient-to-br from-green-50 to-emerald-50 border-green-200">
        <CardContent className="p-6 text-center">
          <div className="w-16 h-16 bg-green-500 rounded-full flex items-center justify-center mx-auto mb-4">
            <CheckCircle2 className="w-8 h-8 text-white" />
          </div>
          <h3 className="text-lg font-semibold text-green-800 mb-2">Check-in Complete!</h3>
          <p className="text-green-600">Thank you for taking care of yourself today. Keep up the great work!</p>
        </CardContent>
      </Card>
    )
  }

  return (
    <Card className="h-full">
      <CardHeader>
        <CardTitle className="flex items-center gap-2">
          <div className="w-2 h-2 bg-blue-500 rounded-full"></div>
          Daily Check-in
        </CardTitle>
        <CardDescription>How are you feeling today?</CardDescription>
      </CardHeader>
      <CardContent className="space-y-6">
        {/* Mood Selection */}
        <div>
          <h4 className="text-sm font-medium mb-3">Select your mood:</h4>
          <div className="flex gap-2">
            {moodOptions.map((mood) => (
              <button
                key={mood.value}
                onClick={() => setSelectedMood(mood.value)}
                className={`flex-1 p-3 rounded-lg border transition-all duration-200 hover:scale-105 ${
                  selectedMood === mood.value
                    ? "border-blue-500 bg-blue-50 shadow-md"
                    : "border-gray-200 hover:border-gray-300"
                }`}
              >
                <div className="text-2xl mb-1">{mood.emoji}</div>
                <div className={`text-xs font-medium ${selectedMood === mood.value ? "text-blue-700" : "text-gray-600"}`}>
                  {mood.label}
                </div>
              </button>
            ))}
          </div>
        </div>

        {/* Wellness Checklist */}
        <div>
          <h4 className="text-sm font-medium mb-3">Wellness checklist:</h4>
          <div className="space-y-2">
            {checklistItems.map((item, index) => (
              <button
                key={index}
                onClick={() => toggleChecklistItem(index)}
                className="flex items-center gap-3 w-full p-2 rounded-md hover:bg-gray-50 transition-colors"
              >
                {checkedItems.has(index) ? (
                  <CheckCircle2 className="w-4 h-4 text-green-500" />
                ) : (
                  <Circle className="w-4 h-4 text-gray-400" />
                )}
                <span className={`text-sm ${checkedItems.has(index) ? "text-green-700 line-through" : "text-gray-700"}`}>
                  {item}
                </span>
              </button>
            ))}
          </div>
        </div>

        <Button 
          onClick={handleComplete} 
          disabled={selectedMood === null}
          className="w-full"
        >
          Complete Check-in
        </Button>
      </CardContent>
    </Card>
  )
}