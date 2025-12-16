// Function to add a new item to the desired list
function addItem() {
    const input = document.getElementById('itemInput');
    const quantityInput = document.getElementById('quantityInput');
    const itemText = input.value.trim();
    const quantity = parseInt(quantityInput.value) || 1;
    
    if (itemText !== '') {
        const desiredList = document.getElementById('desiredList');
        const li = createListItem(itemText, quantity);
        desiredList.appendChild(li);
        input.value = '';
        quantityInput.value = '1';
    }
}

// Function to create a new list item
function createListItem(text, quantity) {
    const li = document.createElement('li');
    
    // Create item text span
    const itemSpan = document.createElement('span');
    itemSpan.textContent = text;
    
    // Create quantity badge
    const quantityBadge = document.createElement('span');
    quantityBadge.className = 'quantity-badge';
    quantityBadge.textContent = `×${quantity}`;
    
    // Add elements to list item
    li.appendChild(itemSpan);
    li.appendChild(quantityBadge);
    
    li.addEventListener('click', moveItem);
    return li;
}

// Function to move items between lists
function moveItem(event) {
    const item = event.target.closest('li');
    if (!item) return;
    
    const parentList = item.parentElement;
    const desiredList = document.getElementById('desiredList');
    const purchasedList = document.getElementById('purchasedList');
    
    // Move item to the other list
    if (parentList === desiredList) {
        purchasedList.appendChild(item);
    } else {
        desiredList.appendChild(item);
    }
}

// Add event listener for Enter key in input field
document.getElementById('itemInput').addEventListener('keypress', function(event) {
    if (event.key === 'Enter') {
        addItem();
    }
});
