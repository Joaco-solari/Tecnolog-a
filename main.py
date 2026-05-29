"""
GuardiánClima ITBA - Aplicación Principal
Challenge Tecnológico Integrador - Aplicación de Consola Python
"""

from auth import AuthenticationMenu


def main():
    """Función principal de la aplicación."""
    print("\n" + "="*60)
    print("🌍 BIENVENIDO A GUARDIÁNCLIMA ITBA")
    print("="*60)
    print("\nDesaafío Tecnológico Integrador ITBA")
    print("Análisis Climático con IA e Inteligencia Artificial\n")
    
    # Inicializar menú de autenticación
    auth_menu = AuthenticationMenu()
    
    # Mostrar menú de acceso
    if auth_menu.display_access_menu():
        current_user = auth_menu.get_current_user()
        print(f"\n🎯 Usuario autenticado: {current_user}")
        print("\n" + "="*60)
        print("🔄 MENÚ PRINCIPAL - PRÓXIMAMENTE")
        print("="*60)
        print("El menú principal con consultas de clima, estadísticas")
        print("y consejos de IA estará disponible pronto.")
        print("="*60)
    else:
        print("\n❌ No se pudo completar la autenticación.")


if __name__ == "__main__":
    main()
