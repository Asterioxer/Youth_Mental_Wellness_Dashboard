import { useState } from "react"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../ui/card"
import { Button } from "../ui/button"
import { Input } from "../ui/input"
import { Brain, Send, Lightbulb, Heart, MessageSquare } from "lucide-react"

const aiSuggestions = [
  {
    icon: Heart,
    title: "Stress Relief",
    description: "Try a 5-minute breathing exercise",
    color: "bg-red-50 text-red-700"
  },
  {
    icon: Lightbulb,
    title: "Mindfulness",
    description: "Practice gratitude meditation",
    color: "bg-yellow-50 text-yellow-700"
  },
  {
    icon: MessageSquare,
    title: "Reflection",
    description: "Journal about your goals",
    color: "bg-blue-50 text-blue-700"
  }
]

const quickPrompts = [
  "How can I manage stress?",
  "I'm feeling anxious",
  "Help me sleep better",
  "Boost my confidence"
]

export function AIAssistant() {
  const [message, setMessage] = useState("")
  const [isTyping, setIsTyping] = useState(false)
  const [conversation, setConversation] = useState([
    {
      type: "ai",
      message: "Hi! I'm here to support your mental wellness journey. How are you feeling today?",
      time: "Just now"
    }
  ])

  const sendMessage = async () => {
    if (!message.trim()) return

    // Add user message
    const newConversation = [...conversation, {
      type: "user",
      message: message,
      time: "Just now"
    }]
    setConversation(newConversation)
    setMessage("")
    setIsTyping(true)

    // Simulate AI response
    setTimeout(() => {
      setConversation([...newConversation, {
        type: "ai", 
        message: "Thank you for sharing that with me. It sounds like you're going through something important. Can you tell me more about what's on your mind?",
        time: "Just now"
      }])
      setIsTyping(false)
    }, 1500)
  }

  const useQuickPrompt = (prompt: string) => {
    setMessage(prompt)
  }

  return (
    <Card className="h-full flex flex-col">
      <CardHeader>
        <CardTitle className="flex items-center gap-2">
          <Brain className="w-5 h-5 text-purple-500" />
          AI Wellness Assistant
        </CardTitle>
        <CardDescription>Your personal mental health companion</CardDescription>
      </CardHeader>
      <CardContent className="flex-1 flex flex-col space-y-4">
        {/* AI Suggestions */}
        <div>
          <h4 className="text-sm font-medium mb-3">Personalized suggestions:</h4>
          <div className="space-y-2">
            {aiSuggestions.map((suggestion, index) => (
              <div key={index} className={`p-3 rounded-lg ${suggestion.color}`}>
                <div className="flex items-start gap-3">
                  <suggestion.icon className="w-4 h-4 mt-0.5" />
                  <div>
                    <h5 className="text-sm font-medium">{suggestion.title}</h5>
                    <p className="text-xs opacity-80">{suggestion.description}</p>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Chat Interface */}
        <div className="flex-1 flex flex-col">
          <h4 className="text-sm font-medium mb-3">Chat with AI:</h4>
          
          {/* Messages */}
          <div className="flex-1 space-y-3 mb-4 max-h-32 overflow-y-auto">
            {conversation.slice(-2).map((msg, index) => (
              <div key={index} className={`flex ${msg.type === 'user' ? 'justify-end' : 'justify-start'}`}>
                <div className={`max-w-[80%] p-2 rounded-lg text-xs ${
                  msg.type === 'user' 
                    ? 'bg-blue-500 text-white' 
                    : 'bg-gray-100 text-gray-800'
                }`}>
                  {msg.message}
                </div>
              </div>
            ))}
            {isTyping && (
              <div className="flex justify-start">
                <div className="bg-gray-100 text-gray-800 p-2 rounded-lg text-xs">
                  <div className="flex gap-1">
                    <div className="w-1 h-1 bg-gray-500 rounded-full animate-pulse"></div>
                    <div className="w-1 h-1 bg-gray-500 rounded-full animate-pulse delay-100"></div>
                    <div className="w-1 h-1 bg-gray-500 rounded-full animate-pulse delay-200"></div>
                  </div>
                </div>
              </div>
            )}
          </div>

          {/* Quick Prompts */}
          <div className="grid grid-cols-2 gap-1 mb-3">
            {quickPrompts.map((prompt, index) => (
              <button
                key={index}
                onClick={() => useQuickPrompt(prompt)}
                className="text-xs p-2 bg-purple-50 text-purple-700 rounded-md hover:bg-purple-100 transition-colors"
              >
                {prompt}
              </button>
            ))}
          </div>

          {/* Input */}
          <div className="flex gap-2">
            <Input
              placeholder="Type your message..."
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && sendMessage()}
              className="text-sm"
            />
            <Button size="sm" onClick={sendMessage} disabled={!message.trim()}>
              <Send className="w-3 h-3" />
            </Button>
          </div>
        </div>
      </CardContent>
    </Card>
  )
}