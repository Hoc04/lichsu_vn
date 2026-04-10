from django.db import models

class Dynasty(models.Model):
    """Triều đại hoặc giai đoạn lịch sử"""
    name = models.CharField(max_length=100, unique=True)  # Ví dụ: Nhà Ngô, Nhà Đinh...
    description = models.TextField(blank=True)
    order = models.PositiveSmallIntegerField(default=0)    # Để sắp xếp theo thứ tự thời gian
    slug = models.SlugField(max_length=100, unique=True, blank=True) # Dùng cho URL

    def save(self, *args, **kwargs):
        if not self.slug:
            from django.utils.text import slugify
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['order']
        verbose_name_plural = "Dynasties"

class Lesson(models.Model):
    """Bài học ứng với mỗi triều đại / sự kiện"""
    dynasty = models.ForeignKey(Dynasty, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=200)
    content = models.TextField(help_text="Mô tả ngắn gọn về triều đại")
    video_url = models.URLField(help_text="Link YouTube đầy đủ (có timestamp nếu muốn)")
    # Lưu thời gian bắt đầu riêng (tính bằng giây) để tạo embed link chính xác
    youtube_start_seconds = models.PositiveIntegerField(default=0, help_text="Thời gian bắt đầu (giây)")
    thumbnail = models.ImageField(upload_to='thumbnails/', blank=True, null=True)

    def get_embed_url(self):
        """Trích xuất YouTube video ID và tạo link embed có start time"""
        import re
        from urllib.parse import urlparse, parse_qs
        url = self.video_url
        # Xử lý nhiều định dạng URL YouTube
        if 'youtu.be' in url:
            video_id = url.split('/')[-1].split('?')[0]
        else:
            parsed = urlparse(url)
            if parsed.query:
                video_id = parse_qs(parsed.query).get('v')
                if video_id:
                    video_id = video_id[0]
                else:
                    video_id = parsed.path.split('/')[-1]
            else:
                video_id = parsed.path.split('/')[-1]
        return f"https://www.youtube.com/embed/{video_id}?start={self.youtube_start_seconds}"

    def __str__(self):
        return self.title

class Question(models.Model):
    """Câu hỏi trắc nghiệm"""
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='questions')
    text = models.CharField(max_length=500)
    # Có thể thêm giải thích sau

    def __str__(self):
        return self.text[:50]

class Choice(models.Model):
    """Lựa chọn cho câu hỏi"""
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='choices')
    text = models.CharField(max_length=200)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.text} ({'Đúng' if self.is_correct else 'Sai'})"
