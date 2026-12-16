from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from quiz.models import GameSession, Question, Team, QuizType
from .models import Moderator


class CategoryTests(TestCase):
    def test_both_games(self):
        user = User.objects.create_user('host')
        Moderator.objects.get_or_create(user=user)
        self.client.force_login(user)
        team = Team.objects.create(name='Тест', password='test')
        questions = {c: Question.objects.create(text='Question_'+c, category=c) for c in QuizType.values}
        for c, label in QuizType.choices:
            self.client.post(reverse('moderator:gamesession_create'), {'name': c, 'category': c})
            game = GameSession.objects.get(category=c)
            detail = reverse('moderator:gamesession_detail', args=[game.pk])
            self.assertContains(self.client.get(detail), label)
            start = reverse('moderator:start_game_session', args=[game.pk])
            self.assertRedirects(self.client.post(start), detail)
            url = reverse('moderator:select_question', args=[game.pk])
            self.assertEqual(list(self.client.get(url).context['questions']), [questions[c]])
            self.client.post(url, {'question_ids': [q.pk for q in questions.values()]})
            self.assertFalse(game.game_questions.exists())
            self.client.post(url, {'question_ids': [questions[c].pk]})
            self.assertEqual(game.game_questions.get().question, questions[c])
            self.assertContains(self.client.get(detail), questions[c].text)
            self.assertRedirects(self.client.post(start, {'next': detail}),
                                 reverse('quiz:moderator_game', args=[game.pk]))
            game.refresh_from_db()
            self.assertEqual(game.status, 'active')
            self.assertContains(self.client.get(reverse('quiz:moderator_game', args=[game.pk])), label)
            session = self.client.session
            session.update({'team_id': team.id, 'game_session_id': game.id})
            session.save()
            self.assertContains(self.client.get(reverse('quiz:game')), label)
