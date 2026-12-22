// FoodLens AI - Food Scanner Interactive Logic

let activeFoodData = null;
let activePortion = 'medium';
let currentUploadedFile = null;

document.addEventListener('DOMContentLoaded', function() {
    const dropzone = document.getElementById('dropzoneArea');
    const fileInput = document.getElementById('fileUploadInput');
    const cameraInput = document.getElementById('cameraUploadInput');
    const btnChooseFile = document.getElementById('btnChooseFile');
    const btnCaptureCamera = document.getElementById('btnCaptureCamera');
    const btnRemoveImage = document.getElementById('btnRemoveImage');
    const btnResetImage = document.getElementById('btnResetImage');
    const btnAnalyzeFood = document.getElementById('btnAnalyzeFood');

    const dropzonePrompt = document.getElementById('dropzonePrompt');
    const dropzonePreview = document.getElementById('dropzonePreview');
    const dropzoneLoading = document.getElementById('dropzoneLoading');
    const previewImg = document.getElementById('previewImageElement');
    const alertBanner = document.getElementById('scannerAlertBanner');
    const alertText = document.getElementById('scannerAlertText');

    // 1. File Selection Buttons
    if (btnChooseFile && fileInput) {
        btnChooseFile.addEventListener('click', (e) => {
            e.stopPropagation();
            fileInput.click();
        });
    }

    if (btnCaptureCamera && cameraInput) {
        btnCaptureCamera.addEventListener('click', (e) => {
            e.stopPropagation();
            cameraInput.click();
        });
    }

    // 2. Drag & Drop Events
    if (dropzone) {
        ['dragenter', 'dragover'].forEach(eventName => {
            dropzone.addEventListener(eventName, (e) => {
                e.preventDefault();
                e.stopPropagation();
                dropzone.classList.add('dragover');
            }, false);
        });

        ['dragleave', 'drop'].forEach(eventName => {
            dropzone.addEventListener(eventName, (e) => {
                e.preventDefault();
                e.stopPropagation();
                dropzone.classList.remove('dragover');
            }, false);
        });

        dropzone.addEventListener('drop', (e) => {
            const dt = e.dataTransfer;
            const files = dt.files;
            if (files && files.length > 0) {
                handleSelectedImage(files[0]);
            }
        });
    }

    // 3. File Input Changes
    if (fileInput) {
        fileInput.addEventListener('change', function() {
            if (this.files && this.files.length > 0) {
                handleSelectedImage(this.files[0]);
            }
        });
    }

    if (cameraInput) {
        cameraInput.addEventListener('change', function() {
            if (this.files && this.files.length > 0) {
                handleSelectedImage(this.files[0]);
            }
        });
    }

    // 4. Handle Selected File
    function handleSelectedImage(file) {
        hideAlert();
        const validExtensions = ['image/jpeg', 'image/jpg', 'image/png', 'image/webp'];
        if (!validExtensions.includes(file.type.toLowerCase())) {
            showAlert('Please select a valid image file (JPG, PNG, or WEBP).');
            return;
        }

        // 10MB limit
        if (file.size > 10 * 1024 * 1024) {
            showAlert('File size exceeds the 10MB limit. Please choose a smaller image.');
            return;
        }

        currentUploadedFile = file;

        // Preview
        const reader = new FileReader();
        reader.onload = function(e) {
            previewImg.src = e.target.result;
            dropzonePrompt.classList.add('d-none');
            dropzoneLoading.classList.add('d-none');
            dropzonePreview.classList.remove('d-none');
        };
        reader.readAsDataURL(file);
    }

    // 5. Reset & Remove
    function resetUploader() {
        currentUploadedFile = null;
        if (fileInput) fileInput.value = '';
        if (cameraInput) cameraInput.value = '';
        previewImg.src = '';
        dropzonePreview.classList.add('d-none');
        dropzoneLoading.classList.add('d-none');
        dropzonePrompt.classList.remove('d-none');
        hideAlert();
    }

    if (btnRemoveImage) btnRemoveImage.addEventListener('click', resetUploader);
    if (btnResetImage) btnResetImage.addEventListener('click', resetUploader);

    // 6. Analyze Food Trigger
    if (btnAnalyzeFood) {
        btnAnalyzeFood.addEventListener('click', function() {
            if (!currentUploadedFile) {
                showAlert('Please select or capture a food photo first.');
                return;
            }

            hideAlert();
            dropzonePreview.classList.add('d-none');
            dropzoneLoading.classList.remove('d-none');

            const formData = new FormData();
            formData.append('image', currentUploadedFile);

            fetch('/analyze', {
                method: 'POST',
                body: formData
            })
            .then(res => res.json())
            .then(data => {
                dropzoneLoading.classList.add('d-none');
                dropzonePreview.classList.remove('d-none');

                if (!data.success) {
                    showAlert(data.error || 'Failed to analyze the image.');
                    return;
                }

                const ai = data.ai_result;
                if (!ai.is_food && ai.is_food !== null) {
                    showAlert('No food detected in this image. Please take a clearer picture of your meal.');
                    return;
                }

                if (data.matched_food) {
                    displayDetectedFood(data.matched_food, ai, data.alternatives);
                } else if (ai.food_name) {
                    // Food recognized by AI but not in database
                    showAlert(`AI identified this as "${ai.food_name}", but exact nutrition values were not found in the local catalog. You can search manually below!`);
                    document.getElementById('manualSearchInput').value = ai.food_name;
                    triggerAutocomplete(ai.food_name);
                } else {
                    showAlert(ai.error || 'Could not determine food details. Please search below.');
                }
            })
            .catch(err => {
                dropzoneLoading.classList.add('d-none');
                dropzonePreview.classList.remove('d-none');
                showAlert('Network error while processing image. Please try again.');
            });
        });
    }

    function showAlert(msg) {
        if (alertText && alertBanner) {
            alertText.textContent = msg;
            alertBanner.classList.remove('d-none');
        }
    }

    function hideAlert() {
        if (alertBanner) alertBanner.classList.add('d-none');
    }

    // 7. Manual Search Autocomplete
    const searchInput = document.getElementById('manualSearchInput');
    const dropdown = document.getElementById('autocompleteDropdown');
    const btnManualSearch = document.getElementById('btnManualSearch');

    let debounceTimer = null;

    if (searchInput) {
        searchInput.addEventListener('input', function() {
            clearTimeout(debounceTimer);
            const query = this.value.trim();
            if (query.length < 1) {
                dropdown.classList.add('d-none');
                dropdown.innerHTML = '';
                return;
            }
            debounceTimer = setTimeout(() => {
                triggerAutocomplete(query);
            }, 250);
        });

        // Close dropdown when clicking outside
        document.addEventListener('click', (e) => {
            if (!e.target.closest('#manualSearchInput') && !e.target.closest('#autocompleteDropdown')) {
                dropdown.classList.add('d-none');
            }
        });
    }

    if (btnManualSearch && searchInput) {
        btnManualSearch.addEventListener('click', () => {
            const query = searchInput.value.trim();
            if (query) triggerAutocomplete(query);
        });
    }

    function triggerAutocomplete(query) {
        fetch(`/api/search?q=${encodeURIComponent(query)}`)
        .then(res => res.json())
        .then(items => {
            dropdown.innerHTML = '';
            if (items.length === 0) {
                dropdown.innerHTML = '<div class="p-3 text-muted text-xs text-center">No matching foods found in catalog.</div>';
                dropdown.classList.remove('d-none');
                return;
            }

            items.forEach(item => {
                const row = document.createElement('div');
                row.className = 'autocomplete-item';
                row.innerHTML = `
                    <div>
                        <strong class="text-dark d-block text-sm">${item.name_en}</strong>
                        ${item.name_ta ? `<small class="text-success">${item.name_ta}</small>` : ''}
                        <small class="text-muted ms-2 text-xxs">(${item.category})</small>
                    </div>
                    <span class="badge bg-light text-dark border">${item.calories} kcal</span>
                `;
                row.addEventListener('click', () => {
                    dropdown.classList.add('d-none');
                    searchInput.value = item.name_en;
                    // Fetch full food item
                    fetch(`/nutrition/${item.id}?portion=medium`)
                        .then(() => {
                            // Fetch via API or simulate
                            loadFoodDirectly(item.id);
                        });
                });
                dropdown.appendChild(row);
            });
            dropdown.classList.remove('d-none');
        });
    }

    function loadFoodDirectly(foodId) {
        // Fetch food search result with id
        fetch(`/api/search?q=`)
            .then(res => res.json())
            .then(() => {
                // Redirect or open nutrition
                window.location.href = `/nutrition/${foodId}`;
            });
    }

    // 8. Display Food & Calculate Portions
    function displayDetectedFood(food, aiResult, alternatives) {
        activeFoodData = food;
        activePortion = 'medium';

        const resultCard = document.getElementById('recognitionResultCard');
        resultCard.classList.remove('d-none');

        // Titles & Meta
        document.getElementById('resultFoodTitle').textContent = food.name_en;
        const subTitles = [];
        if (food.name_ta) subTitles.push(food.name_ta);
        if (food.name_hi) subTitles.push(food.name_hi);
        document.getElementById('resultFoodSubtitles').textContent = subTitles.join(' • ');

        const conf = aiResult && aiResult.confidence ? Math.round(aiResult.confidence * 100) : 95;
        document.getElementById('resultConfidenceBadge').textContent = `Confidence: ${conf}%`;
        document.getElementById('resultCategoryBadge').textContent = food.category_name || 'Traditional';
        document.getElementById('resultServingDescription').textContent = `${food.serving_description || '1 serving'} (${food.serving_size_g || 100}g)`;
        document.getElementById('resultIngredientsText').textContent = food.ingredients_en || 'Natural regional ingredients';
        document.getElementById('linkViewFullDetail').href = `/nutrition/${food.id}`;

        // Render Nutrition for Medium portion
        renderNutritionValues(activeFoodData, 'medium');

        // Alternatives
        const altWrapper = document.getElementById('alternativesWrapper');
        const altContainer = document.getElementById('alternativesListContainer');
        altContainer.innerHTML = '';

        if (alternatives && alternatives.length > 0) {
            altWrapper.classList.remove('d-none');
            alternatives.forEach(alt => {
                const btn = document.createElement('a');
                btn.href = `/nutrition/${alt.id}`;
                btn.className = 'btn btn-outline-secondary btn-sm rounded-pill';
                btn.innerHTML = `${alt.name_en} ${alt.name_ta ? `(${alt.name_ta})` : ''} • <small>${alt.calories} kcal</small>`;
                altContainer.appendChild(btn);
            });
        } else {
            altWrapper.classList.add('d-none');
        }

        // Scroll to results smoothly
        resultCard.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }

    // 9. Portion Buttons & Calculation
    const portionButtons = document.querySelectorAll('.portion-btn');
    portionButtons.forEach(btn => {
        btn.addEventListener('click', function() {
            portionButtons.forEach(b => {
                b.classList.remove('btn-success', 'active');
                b.classList.add('btn-outline-success');
            });
            this.classList.remove('btn-outline-success');
            this.classList.add('btn-success', 'active');

            activePortion = this.getAttribute('data-portion');
            document.getElementById('customGramsInput').value = '';
            if (activeFoodData) {
                renderNutritionValues(activeFoodData, activePortion);
            }
        });
    });

    const btnCustomGrams = document.getElementById('btnApplyCustomGrams');
    if (btnCustomGrams) {
        btnCustomGrams.addEventListener('click', function() {
            const grams = parseFloat(document.getElementById('customGramsInput').value);
            if (!grams || grams < 5) {
                showToastNotification('Please enter a valid weight in grams.', 'warning');
                return;
            }
            portionButtons.forEach(b => {
                b.classList.remove('btn-success', 'active');
                b.classList.add('btn-outline-success');
            });
            renderNutritionValues(activeFoodData, 'custom', grams);
        });
    }

    function renderNutritionValues(food, portion, customGrams = null) {
        const multipliers = { small: 0.6, medium: 1.0, large: 1.5, extra_large: 2.0 };
        const baseServing = food.serving_size_g || 100;
        let mult = multipliers[portion] || 1.0;

        if (portion === 'custom' && customGrams) {
            mult = customGrams / baseServing;
            document.getElementById('resultServingDescription').textContent = `Custom portion (${Math.round(customGrams)}g)`;
        } else {
            document.getElementById('resultServingDescription').textContent = `${food.serving_description || '1 serving'} (${Math.round(baseServing * mult)}g)`;
        }

        const calories = Math.round((food.calories || 0) * mult * 10) / 10;
        const protein = Math.round((food.protein || 0) * mult * 10) / 10;
        const carbs = Math.round((food.carbohydrates || 0) * mult * 10) / 10;
        const fat = Math.round((food.fat || 0) * mult * 10) / 10;
        const fiber = Math.round((food.fiber || 0) * mult * 10) / 10;
        const sugar = Math.round((food.sugar || 0) * mult * 10) / 10;

        document.getElementById('valCalories').textContent = calories;
        document.getElementById('valProtein').textContent = protein;
        document.getElementById('valCarbs').textContent = carbs;
        document.getElementById('valFat').textContent = fat;
        document.getElementById('valFiber').textContent = fiber;
        document.getElementById('valSugar').textContent = sugar;

        // Macronutrient Bar Split
        const totalMacroCal = (protein * 4) + (carbs * 4) + (fat * 9);
        if (totalMacroCal > 0) {
            const pPct = Math.round(((protein * 4) / totalMacroCal) * 100);
            const cPct = Math.round(((carbs * 4) / totalMacroCal) * 100);
            const fPct = Math.round(((fat * 9) / totalMacroCal) * 100);

            document.getElementById('barProtein').style.width = pPct + '%';
            document.getElementById('barCarbs').style.width = cPct + '%';
            document.getElementById('barFat').style.width = fPct + '%';
            document.getElementById('macroRatioSummary').textContent = `${pPct}% Protein • ${cPct}% Carbs • ${fPct}% Fat`;
        }
    }

    // 10. Action Buttons: Favorite & Add to Log
    const btnFavResult = document.getElementById('btnToggleFavoriteResult');
    if (btnFavResult) {
        btnFavResult.addEventListener('click', function() {
            if (!activeFoodData) return;
            fetch('/favorites/toggle', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ food_id: activeFoodData.id })
            })
            .then(res => res.json())
            .then(data => {
                if (data.success) {
                    if (data.favorited) {
                        btnFavResult.className = 'btn btn-danger w-100 rounded-pill py-2';
                        btnFavResult.innerHTML = '<i class="fa-solid fa-heart me-2"></i>Saved to Favorites';
                        showToastNotification('Food saved to your favorites!', 'success');
                    } else {
                        btnFavResult.className = 'btn btn-outline-danger w-100 rounded-pill py-2';
                        btnFavResult.innerHTML = '<i class="fa-regular fa-heart me-2"></i>Add to Favorites';
                        showToastNotification('Removed from favorites.', 'info');
                    }
                } else {
                    showToastNotification(data.error || 'Please log in to save favorites.', 'warning');
                }
            });
        });
    }

    const btnLogResult = document.getElementById('btnAddToLogResult');
    if (btnLogResult) {
        btnLogResult.addEventListener('click', function() {
            if (!activeFoodData) return;
            const customGramsVal = document.getElementById('customGramsInput').value;
            fetch('/log/add', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    food_id: activeFoodData.id,
                    portion: activePortion,
                    grams: customGramsVal || null
                })
            })
            .then(res => res.json())
            .then(data => {
                if (data.success) {
                    showToastNotification(data.message, 'success');
                } else {
                    showToastNotification(data.error || 'Please sign in to log meals.', 'warning');
                }
            });
        });
    }
});

