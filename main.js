document.addEventListener('DOMContentLoaded', () => {
    // 1. Sticky Navbar Effect
    const navbar = document.getElementById('navbar');
    let lastScroll = 0;

    window.addEventListener('scroll', () => {
        const currentScroll = window.pageYOffset;
        if (navbar) {
            // Give it a solid glass effect immediately after scrolling down a bit
            if (currentScroll > 50) {
                navbar.classList.add('glass');
                navbar.classList.remove('bg-transparent');
                navbar.classList.add('border-b', 'border-white/10');
            } else {
                navbar.classList.remove('glass');
                navbar.classList.add('bg-transparent');
                navbar.classList.remove('border-b', 'border-white/10');
            }

            // Auto-hide on scroll down, show on scroll up
            if (currentScroll > lastScroll && currentScroll > 200) {
                navbar.style.transform = 'translateY(-100%)';
            } else {
                navbar.style.transform = 'translateY(0)';
            }
        }
        lastScroll = currentScroll;
    });

    // 2. Mobile Menu Toggle
    const mobileMenuBtn = document.getElementById('mobile-menu-btn');
    const mobileMenu = document.getElementById('mobile-menu');
    if (mobileMenuBtn && mobileMenu) {
        mobileMenuBtn.addEventListener('click', () => {
            mobileMenu.classList.toggle('hidden');
        });
    }

    // 3. AI Chatbot Interactivity
    const chatBtn = document.getElementById('ai-chat-btn');
    const chatBox = document.getElementById('ai-chat-box');
    const chatClose = document.getElementById('chat-close');
    const chatInput = document.getElementById('chat-input');
    const chatSendBtn = document.getElementById('chat-send');
    const chatMessages = document.getElementById('chat-messages');
    
    if (chatBtn && chatBox && chatClose) {
        chatBtn.addEventListener('click', () => {
            chatBox.classList.remove('hidden');
            chatBox.classList.add('animate-fade-in');
        });
        
        chatClose.addEventListener('click', () => {
            chatBox.classList.add('hidden');
        });

        // Chat logic
        const appendMessage = (text, isUser = false) => {
            const div = document.createElement('div');
            if(isUser) {
                div.className = 'bg-white/10 text-white p-3 rounded-lg rounded-tr-none self-end max-w-[85%] border border-white/5 mt-2 animate-fade-in text-sm';
            } else {
                div.className = 'bg-brand-gold/20 text-white p-3 rounded-lg rounded-tl-none self-start max-w-[85%] border border-brand-gold/30 mt-2 animate-fade-in text-sm';
            }
            div.textContent = text;
            chatMessages.appendChild(div);
            chatMessages.scrollTop = chatMessages.scrollHeight;
        };

        const handleChatSubmit = () => {
            const text = chatInput.value.trim();
            if(text) {
                appendMessage(text, true);
                chatInput.value = '';
                
                // Simulate bot response
                setTimeout(() => {
                    const responses = [
                        "I'd be delighted to help with that. Our concierge team has been notified.",
                        "Excellent choice. Let me show you some availability for those dates.",
                        "All our beachfront villas include a private chef and chauffeur.",
                        "Aura Elite membership grants you access to unlisted properties. Shall I send details?"
                    ];
                    appendMessage(responses[Math.floor(Math.random() * responses.length)]);
                }, 1000);
            }
        };

        if(chatSendBtn && chatInput) {
            chatSendBtn.addEventListener('click', handleChatSubmit);
            chatInput.addEventListener('keypress', (e) => {
                if(e.key === 'Enter') handleChatSubmit();
            });
        }
    }

    // 4. Reveal Animations on Scroll
    const revealElements = document.querySelectorAll('.reveal');
    const revealOnScroll = () => {
        const windowHeight = window.innerHeight;
        const revealPoint = 75;

        revealElements.forEach(el => {
            const revealTop = el.getBoundingClientRect().top;
            if (revealTop < windowHeight - revealPoint) {
                el.classList.add('animate-slide-up');
                el.classList.remove('opacity-0');
            }
        });
    };
    
    window.addEventListener('scroll', revealOnScroll);
    revealOnScroll(); // Trigger initially

    // 5. Image Gallery logic (Details Page)
    const galleryItems = document.querySelectorAll('.gallery-item');
    const mainImage = document.getElementById('main-gallery-image');
    
    if (galleryItems.length > 0 && mainImage) {
        galleryItems.forEach(item => {
            item.addEventListener('click', function() {
                const img = this.querySelector('img');
                if (img) {
                    mainImage.src = img.src;
                }
            });
        });
    }

    // 6. Generic Form Submit Toast
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        // If it's the search form or newsletter, don't prevent default unless we want to
        if(form.action && form.action.includes('listing.html')) return;
        
        form.addEventListener('submit', (e) => {
            e.preventDefault();
            
            // Create toast
            const toast = document.createElement('div');
            toast.className = 'fixed top-24 right-6 bg-brand-gold text-brand-dark px-6 py-4 rounded-xl font-bold shadow-2xl animate-slide-up z-50 flex items-center gap-3';
            toast.innerHTML = `<i class="ri-check-line text-xl"></i> <span>Request received successfully!</span>`;
            document.body.appendChild(toast);
            
            setTimeout(() => {
                toast.classList.add('opacity-0', 'transition-opacity');
                setTimeout(() => toast.remove(), 500);
            }, 3000);
            
            form.reset();
        });
    });

    // 7. Filter Toggle Active State (Listing Page)
    const filterButtons = document.querySelectorAll('.filter-btn');
    filterButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            btn.classList.toggle('text-brand-gold');
            btn.classList.toggle('text-gray-300');
        });
    });
});
