""" Switch model definition using Pydantic. """

from pydantic import BaseModel

class Switch(BaseModel):
    """ Represents a network switch with basic attributes. """
    id: str
    name: str
    model: str
    ip_address: str
    ports: int = 8  # Default to 8 ports if not specified
    password: str

    def __str__(self):
        return (
            f"Switch: id={self.id}, name={self.name}, ip_address={self.ip_address}, "
            f"model={self.model}, ports={self.ports}"
        )
