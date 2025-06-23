export default function GlobalFunction() {
  return {
    openMenu: false,
    openUserMenu: true,
    editName: false,

    toggleMobileMenu() {
      this.openMenu = !this.openMenu;
    },

    toggleEditName() {
      this.editName = !this.editName;
    },

    toggleUserMenu() {
      this.openUserMenu = !this.openUserMenu;
    },
  };
}
