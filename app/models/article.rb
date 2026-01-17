class Article < ActiveRecord::Base
  has_many :comments, dependent: :destroy

  validates :title, presence: true, length: { minimum: 3, maximum: 100 }
  validates :body, presence: true, length: { minimum: 10 }
end
