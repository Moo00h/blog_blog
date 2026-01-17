# This file should contain all the record creation needed to seed the database with its default values.
# The data can then be loaded with the rake db:seed (or created alongside the db with db:setup).

# Clear existing data
Comment.destroy_all
Article.destroy_all

# Create sample articles
article1 = Article.create!(
  title: 'Welcome to My Blog',
  body: <<-BODY
    Welcome to my awesome blog! This is the first post to get things started.

    I'm excited to share my thoughts, ideas, and experiences with you all. This blog will cover
    a variety of topics including technology, programming, and general life musings.

    Feel free to leave comments and engage with the content. I'd love to hear your thoughts!

    Stay tuned for more posts coming soon!
  BODY
)

article2 = Article.create!(
  title: 'Getting Started with Ruby on Rails',
  body: <<-BODY
    Ruby on Rails is an amazing web framework that makes building web applications fun and productive.

    In this post, I'll share some of my favorite aspects of Rails:

    1. Convention over Configuration - Rails makes sensible defaults so you can focus on building
    2. MVC Architecture - Clean separation of concerns
    3. Active Record - Elegant database interactions
    4. Asset Pipeline - Organized and optimized assets
    5. Large Community - Tons of gems and resources available

    If you're new to Rails, I highly recommend checking out the official Rails Guides.
    They're comprehensive and well-written.

    Happy coding!
  BODY
)

article3 = Article.create!(
  title: 'Best Practices for Web Development',
  body: <<-BODY
    After years of web development, I've learned several best practices that I'd like to share:

    1. Write clean, readable code - Your future self will thank you
    2. Test your code - Automated tests save time and prevent bugs
    3. Use version control - Git is essential for modern development
    4. Security first - Always validate and sanitize user input
    5. Responsive design - Make sure your site works on all devices
    6. Performance matters - Optimize images, minimize requests, use caching
    7. Accessibility - Make your site usable for everyone
    8. Documentation - Comment your code and write good README files

    These practices have served me well and I hope they help you too!
  BODY
)

# Create sample comments
article1.comments.create!(
  commenter: 'Jane Smith',
  body: 'Great first post! Looking forward to reading more from you.'
)

article1.comments.create!(
  commenter: 'John Doe',
  body: 'Welcome to the blogging world! Excited to see what topics you\'ll cover.'
)

article2.comments.create!(
  commenter: 'Rails Developer',
  body: 'Rails is indeed awesome! The Rails Guides are my go-to resource when learning new features.'
)

article3.comments.create!(
  commenter: 'Web Dev Student',
  body: 'Thanks for sharing these best practices. As a beginner, this is really helpful!'
)

article3.comments.create!(
  commenter: 'Senior Developer',
  body: 'All excellent points! I\'d also add: never stop learning and stay curious.'
)

puts "Created #{Article.count} articles"
puts "Created #{Comment.count} comments"
puts "Seed data loaded successfully!"
