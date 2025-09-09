# integrations/manager.py
import json
import os
from pathlib import Path
from datetime import datetime
import streamlit as st

# Importar conectores
try:
    from .connectors.ga4_connector import GA4Connector
    from .connectors.meta_connector import MetaConnector
    from .connectors.mailchimp_connector import MailchimpConnector
    from .connectors.mailerlite_connector import MailerLiteConnector
    from .connectors.klaviyo_connector import KlaviyoConnector
    from .connectors.shopify_connector import ShopifyConnector
    from .connectors.woocommerce_connector import WooCommerceConnector
    from .connectors.csv_connector import CSVConnector
except ImportError:
    # Fallback para desarrollo
    st.error("Error importando conectores. Verifica que todos los archivos estén en la carpeta correcta.")

class IntegrationManager:
    def __init__(self):
        self.config_file = Path("config/integrations.json")
        self.config_file.parent.mkdir(exist_ok=True)
        self.integrations = {}
        self.connectors = {
            'ga4': GA4Connector,
            'meta': MetaConnector,
            'mailchimp': MailchimpConnector,
            'mailerlite': MailerLiteConnector,
            'klaviyo': KlaviyoConnector,
            'shopify': ShopifyConnector,
            'woocommerce': WooCommerceConnector,
            'csv': CSVConnector
        }
        self._load_configurations()
    
    def _load_configurations(self):
        """Cargar configuraciones guardadas"""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r') as f:
                    configs = json.load(f)
                
                for name, config in configs.items():
                    if name in self.connectors:
                        try:
                            self.integrations[name] = self.connectors[name](config)
                        except Exception as e:
                            st.warning(f"Error cargando integración {name}: {e}")
            
            except Exception as e:
                st.error(f"Error cargando configuraciones: {e}")
    
    def _save_configurations(self):
        """Guardar configuraciones"""
        configs = {}
        for name, integration in self.integrations.items():
            if hasattr(integration, 'config'):
                configs[name] = integration.config
        
        try:
            with open(self.config_file, 'w') as f:
                json.dump(configs, f, indent=2)
        except Exception as e:
            st.error(f"Error guardando configuraciones: {e}")
    
    def add_integration(self, name, config):
        """Agregar nueva integración"""
        try:
            if name in self.connectors:
                # Crear instancia del conector
                connector = self.connectors[name](config)
                
                # Probar la conexión
                test_result = connector.test_connection()
                
                if test_result['success']:
                    self.integrations[name] = connector
                    self._save_configurations()
                    return True
                else:
                    st.error(f"Error de conexión: {test_result['error']}")
                    return False
            else:
                st.error(f"Conector '{name}' no disponible")
                return False
        
        except Exception as e:
            st.error(f"Error agregando integración {name}: {e}")
            return False
    
    def remove_integration(self, name):
        """Remover integración"""
        if name in self.integrations:
            del self.integrations[name]
            self._save_configurations()
            return True
        return False
    
    def get_active_integrations(self):
        """Obtener lista de integraciones activas"""
        return list(self.integrations.keys())
    
    def is_configured(self, name):
        """Verificar si una integración está configurada"""
        return name in self.integrations
    
    def get_config(self, name):
        """Obtener configuración de una integración"""
        if name in self.integrations:
            return getattr(self.integrations[name], 'config', {})
        return {}
    
    def get_data(self, name, start_date, end_date):
        """Obtener datos de una integración específica"""
        if name in self.integrations:
            try:
                return self.integrations[name].fetch_data(start_date, end_date)
            except Exception as e:
                st.error(f"Error obteniendo datos de {name}: {e}")
                return {}
        return {}
    
    def test_connection(self, name):
        """Probar conexión de una integración"""
        if name in self.integrations:
            try:
                return self.integrations[name].test_connection()
            except Exception as e:
                return {
                    'success': False,
                    'error': str(e)
                }
        return {
            'success': False,
            'error': 'Integración no encontrada'
        }