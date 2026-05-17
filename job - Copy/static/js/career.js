// Sample data for articles
const articles = [
    {
        id: 1,
        title: "10 Common Interview Mistakes to Avoid",
        excerpt: "Learn how to steer clear of these common pitfalls that can cost you your dream job.",
        category: "Interview Prep",
        image: "https://images.unsplash.com/photo-1552664730-d307ca884978?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80"
    },
    {
        id: 2,
        title: "How to Tailor Your Resume for Each Job Application",
        excerpt: "Discover the art of customizing your resume to stand out from hundreds of applicants.",
        category: "Resume Writing",
        image: "https://images.unsplash.com/photo-1507679799987-c73779587ccf?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80"
    },
    {
        id: 3,
        title: "The Power of Networking: Building Professional Relationships",
        excerpt: "Effective strategies to expand your professional network and create valuable connections.",
        category: "Networking",
        image: "https://images.unsplash.com/photo-1521791136064-7986c2920216?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80"
    }
];

// Sample data for popular tips
const popularTips = [
    {
        id: 1,
        title: "Mastering the STAR Interview Technique",
        excerpt: "Learn how to structure your answers using Situation, Task, Action, Result for maximum impact."
    },
    {
        id: 2,
        title: "The 30-Second Elevator Pitch That Gets You Noticed",
        excerpt: "Craft a compelling introduction that makes people want to know more about you."
    },
    {
        id: 3,
        title: "How to Ask for a Raise (And Actually Get It)",
        excerpt: "Timing, preparation, and approach - the complete guide to negotiating your salary."
    },
    {
        id: 4,
        title: "Transitioning Careers: A Step-by-Step Guide",
        excerpt: "Practical advice for making a successful switch to a new industry or role."
    },
    {
        id: 5,
        title: "Remote Work Success: Productivity Tips",
        excerpt: "Maintain focus and efficiency when working from home or in virtual teams."
    }
];

// Function to display articles
function displayArticles() {
    const articlesGrid = document.getElementById('articlesGrid');
    
    articles.forEach(article => {
        const articleCard = document.createElement('div');
        articleCard.className = 'article-card';
        articleCard.innerHTML = `
            <div class="article-img">
                <img src="${article.image}" alt="${article.title}">
            </div>
            <div class="article-content">
                <span class="article-category">${article.category}</span>
                <h3>${article.title}</h3>
                <p class="article-excerpt">${article.excerpt}</p>
                <a href="mistake.html" class="read-more">Read more <i class="fas fa-arrow-right"></i></a>
            </div>
        `;
        articlesGrid.appendChild(articleCard);
    });
}

// Function to display popular tips
function displayPopularTips() {
    const tipsList = document.getElementById('tipsList');
    
    popularTips.forEach((tip, index) => {
        const tipItem = document.createElement('div');
        tipItem.className = 'tip-item';
        tipItem.innerHTML = `
            <div class="tip-number">${index + 1}</div>
            <div class="tip-content">
                <h3>${tip.title}</h3>
                <p>${tip.excerpt}</p>
                <a href="m.html" class="read-tip">Read tip <i class="fas fa-arrow-right"></i></a>
            </div>
        `;
        tipsList.appendChild(tipItem);
    });
}

// Newsletter form submission
document.getElementById('newsletterForm').addEventListener('submit', function(e) {
    e.preventDefault();
    const email = this.querySelector('input').value;
    
    // Here you would typically send the email to your server
    console.log('Subscribed email:', email);
    
    // Show success message
    alert('Thank you for subscribing to our newsletter!');
    this.reset();
});

// Initialize the page
document.addEventListener('DOMContentLoaded', function() {
    displayArticles();
    displayPopularTips();
    
    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            document.querySelector(this.getAttribute('href')).scrollIntoView({
                behavior: 'smooth'
            });
        });
    });
});