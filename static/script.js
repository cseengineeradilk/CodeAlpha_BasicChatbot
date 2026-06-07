/**
 * PyBot Client-Side Script
 * Manages UI interactions, animations, typing simulation, and asynchronous API calls.
 */

document.addEventListener('DOMContentLoaded', () => {
    // --- DOM Elements selectors ---
    const chatForm = document.getElementById('chatForm');
    const userInput = document.getElementById('userInput');
    const chatTimeline = document.getElementById('chatTimeline');
    const typingIndicator = document.getElementById('typingIndicator');
    const clearChatBtn = document.getElementById('clearChatBtn');
    const sendBtn = document.getElementById('sendBtn');
    const modeToggle = document.getElementById('modeToggle');
    const botStatusText = document.querySelector('.bot-status-text');
    const welcomeTime = document.getElementById('welcomeTime');

    // --- State Variables ---
    let isProcessing = false;
    let useOnlineMode = true;
    let abortController = null;

    function updateHeaderStatus() {
        if (botStatusText) {
            botStatusText.textContent = useOnlineMode
                ? 'Online & ready to help'
                : 'Offline mode enabled';
        }
        if (userInput) {
            userInput.placeholder = useOnlineMode
                ? 'Ask me anything'
                : 'Ask me something about Python, Flask, or coding...';
        }
    }

    if (modeToggle) {
        modeToggle.addEventListener('change', () => {
            useOnlineMode = modeToggle.checked;
            modeToggle.nextElementSibling.textContent = useOnlineMode ? 'Online' : 'Offline';
            updateHeaderStatus();
        });
    }

    if (sendBtn) {
        sendBtn.addEventListener('click', (e) => {
            if (!isProcessing) return;
            e.preventDefault();
            cancelPendingReply();
        });
    }

    updateHeaderStatus();

    // --- Initialize ---
    // Update the initial bot welcome message time to match real current time
    if (welcomeTime) {
        welcomeTime.textContent = formatCurrentTime();
    }
    
    // Focus on input right away for convenient typing
    userInput.focus();

    // --- Event Listeners ---
    // Submit handler (covers click and Enter key inside the form)
    chatForm.addEventListener('submit', (e) => {
        e.preventDefault();
        sendMessage();
    });

    // Clear Chat history button click handler
    clearChatBtn.addEventListener('click', () => {
        if (confirm("Are you sure you want to clear this conversation?")) {
            clearConversation();
        }
    });

    /**
     * Sends the user's message to the Flask server and handles response.
     */
    async function sendMessage() {
        const text = userInput.value.trim();
        
        // Block empty messages or multiple simultaneous submits
        if (!text || isProcessing) return;

        isProcessing = true;
        setFormProcessing(true);

        // 1. Append User Message
        appendMessage('user', text);
        userInput.value = ''; // Reset input immediately

        // 2. Show Typing Indicator with small delay for realism
        showTypingIndicator();

        const requestStartTime = Date.now();
        abortController = new AbortController();

        try {
            // 3. Make POST request to Flask endpoint
            const response = await fetch('/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    message: text,
                    mode: useOnlineMode ? 'online' : 'offline'
                }),
                signal: abortController.signal
            });

            if (!response.ok) {
                throw new Error("Server responded with an error.");
            }

            const data = await response.json();
            
            // 4. Calculate timing to ensure typing indicator shows for at least 1000ms
            const elapsed = Date.now() - requestStartTime;
            const remainingDelay = Math.max(1000 - elapsed, 0);

            setTimeout(() => {
                hideTypingIndicator();
                appendMessage('bot', data.response);
                finalizeTurn();
            }, remainingDelay);

        } catch (error) {
            if (error.name === 'AbortError') {
                console.log('Chat request canceled by user');
                return;
            }

            console.error('Error fetching chatbot reply:', error);
            
            const elapsed = Date.now() - requestStartTime;
            const remainingDelay = Math.max(1000 - elapsed, 0);

            // Display friendly fallback error bubble to the user
            setTimeout(() => {
                hideTypingIndicator();
                appendMessage(
                    'bot', 
                    "⚠️ **Network Error:** I'm having trouble connecting to the backend server. Please verify that the Flask server is running locally!"
                );
                finalizeTurn();
            }, remainingDelay);
        }
    }

    function cancelPendingReply() {
        if (!isProcessing) return;

        abortController?.abort();
        abortController = null;
        hideTypingIndicator();
        appendMessage('bot', '⏸️ Response paused. You can type and send a new message now.');
        finalizeTurn();
    }

    /**
     * Appends a message bubble into the timeline.
     * Supports basic custom markdown rendering like bolding (**text**) or list bullet points.
     */
    function appendMessage(sender, text) {
        const messageRow = document.createElement('div');
        messageRow.classList.add('message-row', `${sender}-row`, 'animated-message');

        // Create avatar icon container
        const avatarDiv = document.createElement('div');
        avatarDiv.classList.add('message-avatar');
        avatarDiv.innerHTML = sender === 'bot' 
            ? '<i class="fa-solid fa-robot"></i>' 
            : '<i class="fa-solid fa-user"></i>';

        // Create message bubble wrapper (holds the bubble text + time)
        const wrapper = document.createElement('div');
        wrapper.classList.add('message-bubble-wrapper');

        const bubble = document.createElement('div');
        bubble.classList.add('message-bubble');
        
        // Parse simple markdown symbols: **text** -> <strong>text</strong> and linebreaks \n -> <br>
        bubble.innerHTML = renderMarkdownSimple(text);

        const timeSpan = document.createElement('span');
        timeSpan.classList.add('message-time');
        timeSpan.textContent = formatCurrentTime();

        // Assemble pieces
        wrapper.appendChild(bubble);
        wrapper.appendChild(timeSpan);
        
        messageRow.appendChild(avatarDiv);
        messageRow.appendChild(wrapper);

        // Insert message BEFORE the typing indicator (which is physically at the bottom of the DOM)
        chatTimeline.insertBefore(messageRow, typingIndicator);
        
        // Automatically scroll to bottom
        scrollToBottom();
    }

    /**
     * Displays the loading animation (typing dots).
     */
    function showTypingIndicator() {
        typingIndicator.classList.remove('hidden');
        // Ensure typing indicator resides physically at the bottom of message list
        chatTimeline.appendChild(typingIndicator);
        scrollToBottom();
    }

    /**
     * Hides the loading animation.
     */
    function hideTypingIndicator() {
        typingIndicator.classList.add('hidden');
    }

    /**
     * Unlocks the user interface form state.
     */
    function finalizeTurn() {
        isProcessing = false;
        setFormProcessing(false);
        userInput.focus();
    }

    /**
     * Enables or disables the input UI state and updates the send button display.
     */
    function setFormProcessing(processing) {
        userInput.disabled = false; // keep input available so user can type while waiting
        sendBtn.disabled = false; // keep the pause button clickable

        if (processing) {
            sendBtn.classList.add('pause-state');
            sendBtn.innerHTML = '<i class="fa-solid fa-pause"></i>';
            sendBtn.style.cursor = 'pointer';
            sendBtn.setAttribute('title', 'Pause waiting for reply');
            sendBtn.setAttribute('aria-label', 'Pause waiting for reply');
        } else {
            sendBtn.classList.remove('pause-state');
            sendBtn.innerHTML = '<i class="fa-solid fa-paper-plane"></i>';
            sendBtn.style.opacity = '1';
            sendBtn.style.cursor = 'pointer';
            sendBtn.setAttribute('title', 'Send message');
            sendBtn.setAttribute('aria-label', 'Send message');
        }
    }

    /**
     * Resets the chat timeline back to initial welcoming layout.
     */
    function clearConversation() {
        // Find and delete all message rows except for the hidden typing row and initial message
        const messageRows = chatTimeline.querySelectorAll('.message-row:not(.typing-row)');
        
        // Keep the very first message as standard onboarding
        for (let i = 1; i < messageRows.length; i++) {
            messageRows[i].remove();
        }
        
        // Focus user input back
        userInput.value = '';
        userInput.focus();
        scrollToBottom();
    }

    /**
     * Smoothly scrolls the timeline area to the bottom.
     */
    function scrollToBottom() {
        chatTimeline.scrollTop = chatTimeline.scrollHeight;
    }

    /**
     * Formats actual client hour-minute format.
     */
    function formatCurrentTime() {
        const now = new Date();
        let hours = now.getHours();
        const minutes = String(now.getMinutes()).padStart(2, '0');
        const ampm = hours >= 12 ? 'PM' : 'AM';
        hours = hours % 12;
        hours = hours ? hours : 12; // convert 0 to 12
        return `${hours}:${minutes} ${ampm}`;
    }

    /**
     * Replaces **text** with <strong>text</strong> and handles escaped line breaks.
     */
    function renderMarkdownSimple(text) {
        // Escaped HTML to prevent injection
        let escaped = text
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;");

        // Convert double asterisks to strong elements
        escaped = escaped.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
        
        // Handle list formatting bullet points (custom bold bullet points)
        escaped = escaped.replace(/•/g, '&bull;');

        // Convert standard newlines to web line breaks
        escaped = escaped.replace(/\n/g, '<br>');
        
        return escaped;
    }
});
