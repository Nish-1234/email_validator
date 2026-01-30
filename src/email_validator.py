"""
Email Validator Module
Simple email validation with syntax and domain checking
"""

import re
import dns.resolver

class EmailValidator:
    """Simple email validator class"""
    
    def __init__(self, check_domain=True):
        self.check_domain = check_domain
        self.pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    def validate(self, email):
        """
        Validate an email address
        Returns: 'VALID' or 'INVALID'
        """
        if not email or not isinstance(email, str):
            return 'INVALID'
        
        email = str(email).strip()
        
        # Check basic syntax
        if not self._check_syntax(email):
            return 'INVALID'
        
        # Check domain if enabled
        if self.check_domain:
            domain = email.split('@')[1]
            if not self._check_domain(domain):
                return 'INVALID'
        
        return 'VALID'
    
    def _check_syntax(self, email):
        """Check email syntax"""
        if '@' not in email or email.count('@') != 1:
            return False
        
        if not re.match(self.pattern, email):
            return False
        
        local, domain = email.split('@')
        
        if len(local) > 64 or len(local) == 0:
            return False
        
        if len(domain) > 255 or len(domain) == 0:
            return False
        
        if '..' in email:
            return False
        
        if local.startswith('.') or local.endswith('.'):
            return False
        
        if '.' not in domain:
            return False
        
        return True
    
    def _check_domain(self, domain):
        """Check if domain exists"""
        try:
            dns.resolver.resolve(domain, 'MX')
            return True
        except dns.resolver.NXDOMAIN:
            return False
        except dns.resolver.NoAnswer:
            try:
                dns.resolver.resolve(domain, 'A')
                return True
            except:
                return False
        except:
            return False
