import { useState } from "react"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../ui/card"
import { Button } from "../ui/button"
import { Textarea } from "../ui/textarea"
import { PenTool, BookOpen, Sparkles } from "lucide-react"

const journalPrompts = [
  "What are three things I'm grateful for today?",
  "How did I show kindness to myself or others?",
  "What challenged me today and how did I handle it?",
  "What's one thing I learned about myself today?",
  "What would I like to focus on tomorrow?",
]

export function JournalEntry() {
  const [entry, setEntry] = useState("")
  const [selectedPrompt, setSelectedPrompt] = useState<string | null>(null)
  const [recentEntries] = useState([
    { date: "Today", preview: "Feeling grateful for the small moments...", mood: "😊" },
    { date: "Yesterday", preview: "Had a challenging day but learned...", mood: "😐" },
    { date: "2 days ago", preview: "Wonderful conversation with a friend...", mood: "😊" },
  ])

  const usePrompt = (prompt: string) => {
    setSelectedPrompt(prompt)
    setEntry(prompt + "\n\n")
  }

  return (
    <Card className="h-full">
      <CardHeader>
        <CardTitle className="flex items-center gap-2">
          <PenTool className="w-5 h-5 text-blue-500" />
          Journal Entry
        </CardTitle>
        <CardDescription>Express your thoughts and feelings</CardDescription>
      </CardHeader>
      <CardContent className="space-y-4">
        {/* Quick Prompts */}
        <div>
          <div className="flex items-center gap-2 mb-3">
            <Sparkles className="w-4 h-4 text-purple-500" />
            <h4 className="text-sm font-medium">Writing prompts:</h4>
          </div>
          <div className="space-y-2">
            {journalPrompts.slice(0, 2).map((prompt, index) => (
              <button
                key={index}
                onClick={() => usePrompt(prompt)}
                className="w-full text-left p-2 text-xs text-gray-600 bg-gray-50 rounded-md hover:bg-gray-100 transition-colors"
              >
                {prompt}
              </button>
            ))}
          </div>
        </div>

        {/* Writing Area */}
        <div>
          <Textarea
            placeholder="Start writing your thoughts..."
            value={entry}
            onChange={(e) => setEntry(e.target.value)}
            className="min-h-[120px] resize-none"
          />
          <div className="flex justify-between items-center mt-2">
            <span className="text-xs text-gray-500">{entry.length} characters</span>
            <Button size="sm" disabled={entry.trim().length === 0}>
              Save Entry
            </Button>
          </div>
        </div>

        {/* Recent Entries */}
        <div>
          <div className="flex items-center gap-2 mb-3">
            <BookOpen className="w-4 h-4 text-green-500" />
            <h4 className="text-sm font-medium">Recent entries:</h4>
          </div>
          <div className="space-y-2">
            {recentEntries.map((entryItem, index) => (
              <div
                key={index}
                className="flex items-center gap-3 p-2 rounded-md hover:bg-gray-50 cursor-pointer transition-colors"
              >
                <span className="text-lg">{entryItem.mood}</span>
                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2">
                    <span className="text-xs text-gray-500">{entryItem.date}</span>
                  </div>
                  <p className="text-sm text-gray-700 truncate">{entryItem.preview}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </CardContent>
    </Card>
  )
}