import logging
from apps.posts.queries import PostsQueries, AdminSkills
from apps.posts.views import PostsViews
from apps.auth.views import RegisterView, LogoutView, LoginView
from core.utils import main_menu, get_user_option, execute_tables
from apps.messages.views import MessageView
from core.utils import main_menu, get_user_option, execute_tables, user_menu, message_menu

logging.basicConfig(level=logging.INFO, filename='logs.log')
logger = logging.getLogger(__name__)


class Menu:
    def main_menu(self):
        option = get_user_option(menu=main_menu, max_option=4)
        if option == "1":
            return self.main_menu()
        elif option == "2":
            result = RegisterView().register()
            if not result:
                print("Something get wrong, try again later")
        elif option == "3":
            user = LoginView().login()
            if user:
                return self.user_menu()
            print("Invalid phone number or password")
        return self.main_menu()

    def user_menu(self):
        option = get_user_option(menu=user_menu, max_option=6)
        if option == "1":
            return self.main_menu()
        elif option == "2":
            PostsViews().productadd()
        elif option == "3":
            PostsViews().productupdate()
        elif option == "4":
            PostsViews().productdelete()
        elif option == "5":
            if MessageView().show_all_users():
                option = get_user_option(message_menu, max_option=2)
                if option == "1":
                    MessageView().send_message()
            return self.user_menu()
        elif option == "6":
            LogoutView().logout_all()
            return self.main_menu()
        return self.user_menu()

    def admin_menu(self):
        option = get_user_option(menu=user_menu, max_option=3)
        if option == "1":
            AdminSkills().show_users()
        elif option == "2":
            AdminSkills().show_post()
        elif option == "3":
            LogoutView().logout_all()
            return self.main_menu()
        return self.admin_menu()


if __name__ == '__main__':
    execute_tables()
    LogoutView.logout_all_users()
    Menu().main_menu()
