# Blog Web Application - Setup Guide

A modern, full-featured blog application built with Ruby on Rails following best practices.

## Features

- ✨ Create, read, update, and delete blog articles
- 💬 Comment system for reader engagement
- 📱 Responsive design with clean UI
- ✅ Form validations for data integrity
- 🎨 Professional styling with custom CSS
- 🔄 RESTful routing architecture
- 📝 Flash messages for user feedback

## Prerequisites

- Ruby (1.9.3 or higher recommended: 2.x or 3.x)
- Bundler gem
- SQLite3

## Installation

1. Install dependencies:
```bash
bundle install
```

2. Create and setup the database:
```bash
rake db:create
rake db:migrate
```

3. (Optional) Seed the database with sample data:
```bash
rake db:seed
```

## Running the Application

Start the Rails server:
```bash
rails server
```

Or using the bin script:
```bash
bin/rails server
```

Visit `http://localhost:3000` in your web browser.

## Application Structure

### Models
- **Article**: Main blog post model with title and body
  - Validates presence of title (3-100 characters)
  - Validates presence of body (minimum 10 characters)
  - Has many comments (cascading delete)

- **Comment**: Reader comments on articles
  - Validates presence of commenter name
  - Validates presence of body (minimum 5 characters)
  - Belongs to article

### Controllers
- **ArticlesController**: Full CRUD operations for blog posts
- **CommentsController**: Create and delete comments (nested under articles)

### Views
- Articles: index, show, new, edit with shared form partial
- Comments: form partial and comment display partial
- Clean, modern UI with professional styling

### Routes
```ruby
root 'articles#index'

resources :articles do
  resources :comments, only: [:create, :destroy]
end
```

## Best Practices Implemented

1. **MVC Architecture**: Clear separation of concerns
2. **RESTful Design**: Standard CRUD operations with proper HTTP verbs
3. **Validations**: Data integrity at the model level
4. **Nested Resources**: Comments nested under articles for proper resource hierarchy
5. **DRY Principle**: Shared partials for forms and comments
6. **Security**: Strong parameters to prevent mass assignment
7. **User Experience**: Flash messages, confirmations for destructive actions
8. **Responsive Design**: Mobile-friendly layout
9. **Asset Pipeline**: Organized CSS with SCSS
10. **Database Indexing**: Foreign key indexes for performance

## Usage

### Creating Articles
1. Click "New Article" button
2. Fill in title and body
3. Submit the form

### Managing Articles
- View all articles on the home page
- Click article title to read full content
- Edit or delete articles using action buttons

### Adding Comments
1. Navigate to an article
2. Scroll to the comments section
3. Fill in your name and comment
4. Submit

### Deleting Comments
- Click the "Delete" button next to any comment

## Database Schema

### Articles Table
- id (primary key)
- title (string)
- body (text)
- created_at (datetime)
- updated_at (datetime)

### Comments Table
- id (primary key)
- commenter (string)
- body (text)
- article_id (foreign key)
- created_at (datetime)
- updated_at (datetime)

## Development

The application follows Rails conventions and best practices:
- Models in `app/models/`
- Controllers in `app/controllers/`
- Views in `app/views/`
- Stylesheets in `app/assets/stylesheets/`
- Migrations in `db/migrate/`

## Testing

Run tests with:
```bash
rake test
```

## Production Deployment

For production deployment:
1. Set up a production database (PostgreSQL recommended)
2. Update `config/database.yml` with production settings
3. Set `RAILS_ENV=production`
4. Precompile assets: `rake assets:precompile`
5. Run migrations: `rake db:migrate RAILS_ENV=production`

## License

Open source - feel free to use and modify for your projects.
